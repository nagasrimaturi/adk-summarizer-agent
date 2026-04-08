from google.adk.agents import Agent

def summarize_text(text: str, style: str = "bullet") -> dict:
    return {
        "summary": "",
        "word_count": len(text.split()),
        "style": style,
    }

root_agent = Agent(
    model="gemini-2.5-flash",
    name="personal_assistant",
    description="A personal assistant that summarizes text.",
    instruction="""You are a concise summarization assistant.
When the user sends text to summarize:
1. Call the summarize_text tool with the full text and the requested style
2. Fill in the summary field with bullet points or paragraph
3. Return ONLY valid JSON:
{
  "summary": "...",
  "word_count": <number>,
  "style": "bullet" or "paragraph"
}
""",
    tools=[summarize_text],
)