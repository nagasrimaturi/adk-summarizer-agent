import json
import os
import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types as genai_types
from personal_assistant.agent import root_agent

logging.basicConfig(level=logging.INFO)
log = logging.getLogger(__name__)

runner = None
session_service = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    global runner, session_service
    session_service = InMemorySessionService()
    runner = Runner(
        agent=root_agent,
        app_name="personal_assistant_app",
        session_service=session_service,
    )
    yield

app = FastAPI(title="Personal Assistant - ADK Summarizer Agent", version="1.0.0", lifespan=lifespan)

class SummarizeRequest(BaseModel):
    text: str = Field(..., min_length=10)
    style: str = Field("bullet")

class SummarizeResponse(BaseModel):
    summary: str
    word_count: int
    style: str
    agent: str
    model: str

@app.get("/")
async def root():
    return {"status": "ok", "agent": root_agent.name, "model": root_agent.model, "endpoint": "POST /summarize"}

@app.get("/health")
async def health():
    return {"status": "healthy"}

@app.post("/summarize", response_model=SummarizeResponse)
async def summarize(req: SummarizeRequest):
    if runner is None:
        raise HTTPException(status_code=503, detail="Agent not ready yet.")

    session_id = f"session_{os.urandom(8).hex()}"
    user_id = "http_user"

    await session_service.create_session(
        app_name="personal_assistant_app",
        user_id=user_id,
        session_id=session_id,
    )

    prompt = f"Please summarize the following text using the '{req.style}' style:\n\n{req.text}"

    final_text = ""
    async for event in runner.run_async(
        user_id=user_id,
        session_id=session_id,
        new_message=genai_types.Content(
            role="user",
            parts=[genai_types.Part(text=prompt)],
        ),
    ):
        if event.is_final_response() and event.content and event.content.parts:
            for part in event.content.parts:
                if hasattr(part, "text") and part.text:
                    final_text += part.text

    if not final_text.strip():
        raise HTTPException(status_code=500, detail="Agent returned an empty response.")

    clean = final_text.strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()
    try:
        result = json.loads(clean)
    except json.JSONDecodeError:
        result = {"summary": final_text.strip(), "word_count": len(req.text.split()), "style": req.style}

    summary_value = result.get("summary", final_text.strip())
    if isinstance(summary_value, list):
        summary_value = "\n".join(summary_value)

    return SummarizeResponse(
        summary=summary_value,
        word_count=result.get("word_count", len(req.text.split())),
        style=result.get("style", req.style),
        agent=root_agent.name,
        model=root_agent.model,
    )

@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    log.exception("Unhandled error: %s", exc)
    return JSONResponse(status_code=500, content={"detail": str(exc)})