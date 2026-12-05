import json, sqlite3
from google.genai import types
from pydantic import BaseModel
from fastapi import FastAPI, HTTPException
from search import embed, client, cosine
app= FastAPI(title="AI Job Matching Assistant")
JOBS = [
    ("Backend Developer","Build REST APIs in python","python,fastapi,sql"),
    ("Data analyst","Write database queries and reports","sql,excel"),
    ("Graphic Designer","Create posters and logos","photoshop,design"),
]

db = sqlite3.connect("matcher.db")
db.execute("CREATE TABLE IF NOT EXISTS jobs(title TEXT PRIMARY KEY, description TEXT, skills TEXT, vector TEXT)")
for title, desc, skills in JOBS:
    vec=json.dumps(embed(f"{title}:{desc},Skills:{skills}"))
    db.execute("INSERT OR REPLACE INTO jobs VALUES (?,?,?,?)",(title,desc,skills,vec))
db.commit()
db.close()
class Candidate(BaseModel):
    skills:list[str]
    interests:str=""
@app.post("/match")
def match(c:Candidate):
    try:
        have={s.strip().lower() for s in c.skills}
        q=embed(f"Skills:{','.join(have)}.Interests:{c.interests}")
        con=sqlite3.connect("matcher.db")
        rows=con.execute("SELECT * FROM jobs").fetchall()
        con.close()
        results = []
        for title,desc,skills,vec in rows:
            need=set(skills.split(","))
            semantic=cosine(q,json.loads(vec))
            overlap=len(have & need)/len(need)
            results.append({"title":title,"description":desc,"score":round(100*(0.5*semantic + 0.5*overlap)),"matched":sorted(have & need),"missing":sorted(need-have)})
        results.sort(key=lambda r: r["score"],reverse=True)
        def get_top_match() ->dict:
            """Return the highest ranked job and its skill gaps."""
            return results[0]
        reply=client.models.generate_content(
            model="gemini-flash-lite-latest",
            contents="Use the tool, then explain the top match in 2 sentences.",
            config=types.GenerateContentConfig(tools=[get_top_match]))
        return {"matches":results,"explanation":reply.text}
    except Exception as e:
        raise HTTPException(status_code=503,detail=str(e))
        