# Personal Assistant — ADK Summarizer Agent

A Text Summarization AI Agent built with Google ADK and Gemini 2.5 Flash, deployed on Google Cloud Run.

## Live Demo
Base URL: https://personal-assistant-agent-564650855102.us-central1.run.app

## What it does
Accepts any text via HTTP POST and returns a structured JSON summary in either bullet points or paragraph format.

## API Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Agent info |
| GET | /health | Health check |
| POST | /summarize | Summarize text |
| GET | /docs | Swagger UI |

## How to use
curl -X POST https://personal-assistant-agent-564650855102.us-central1.run.app/summarize \
  -H "Content-Type: application/json" \
  -d '{"text": "Your text here...", "style": "bullet"}'

## Tech Stack
- Google ADK
- Gemini 2.5 Flash (Vertex AI)
- FastAPI
- Google Cloud Run
- Docker
- Python 3.12
## 🚧 Real Struggles. Real Fixes. Real Learning.

> This wasn't a smooth ride — and that's exactly what made it worth it.

### 💥 Challenge 1 — The Missing Module
**What happened:**
Deployed confidently. Got slapped with this:

**What I learned:**
Not all dependencies are explicit. Sometimes a package needs another package that nobody told you about.

**How I fixed it:**
Hunted down the missing module and added `deprecated>=1.2.14` to requirements.txt. Redeployed. Survived.

---

### 💥 Challenge 2 — Bash Code Inside Python Files
**What happened:**
The terminal command I used to write files accidentally saved the bash command itself inside agent.py. Python tried to run `cat > personal_assistant/agent.py` as Python code. It did not go well.

**What I learned:**
Always verify file contents after creating them via terminal. Never assume.

**How I fixed it:**
Rewrote the files using Cloud Shell Editor directly. Eyes wide open this time.

---

### 💥 Challenge 3 — Container Refused to Start
**What happened:**
Cloud Run kept saying the container failed to start on port 8080. Three deployments. Same error.

**What I learned:**
One corrupted file can break everything downstream. Fix the root cause, not the symptom.

**How I fixed it:**
Traced the error logs line by line until I found the corrupted files from Challenge 2.

---

### 💥 Challenge 4 — Summary Came Back as a List
**What happened:**
The agent was working but Pydantic threw a validation error because Gemini returned the summary as a list instead of a string.

**What I learned:**
Never trust the output format blindly. Always handle edge cases.

**How I fixed it:**
Added a simple isinstance check — if it's a list, join it into a string. Clean and simple.

---

> 💡 Every error above taught me something a tutorial never could.

## Author
Maturi Nagasri
