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

## Author
Maturi Nagasri
