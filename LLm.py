from google import genai
from pydantic import BaseModel
from google.genai import types
client = genai.Client(http_options={"api_version":"v1beta"})
MODEL = "gemini-flash-lite-latest"
class Match(BaseModel):
    score: int
    reason: str
    missing_skills: list[str]
def skill_overlap(have: list[str], need: list[str]) -> list[str]:
     """Return the skills present in both lists"""    
     return sorted({s.lower() for s in have} & {s.lower() for s in need})
try:
     r= client.models.generate_content(
          model=MODEL,
          contents="Candidate:Python,SQL.Job needs:Python,SQL,FastAPI.",
          config=types.GenerateContentConfig(
               system_instruction="You are a fair job matcher.Score 0-100.",
               response_mime_type="application/json",
               response_schema=Match,
          ),
     )
     print(r.parsed)
     print(r.usage_metadata.total_token_count,"tokens")

     r=client.models.generate_content(
          model=MODEL,
          contents="Use the tool: which skills overlap between [Python,SQL] and [SQL,AWS]?",
          config=types.GenerateContentConfig(tools=[skill_overlap]),
     )
     print(r.text)
except Exception as e:
     print("LLM call failed:",e)