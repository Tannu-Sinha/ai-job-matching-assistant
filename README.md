# AI Job Matching Assistant
A learning project that ranks sample jobs for a candidate.

## Features
- FastAPI backend with SQLite storage
- Score: 50% embedding similarity, 50% skill overlap
- Gemini explains the top match using function calling
- Started as a command-line job application tracker (job_application.py)

## Run
```
pip install fastapi uvicorn google-genai pydantic
$env:GEMINI_API_KEY="your-key"
python -m uvicorn app:app --reload --port 8001
```
Open http://127.0.0.1:8001/docs

## Screenshots
![Screenshot 1](match1.jpg)

![Screenshot 2](match2.jpg)

![Screenshot 3](match3.jpg)

## next steps
 PostgreSQL is planned.
