import math
from google import genai
client = genai.Client(http_options={"api_version":"v1beta"})

def embed(text):
    r=client.models.embed_content(model="gemini-embedding-001",contents=text)
    return r.embeddings[0].values

def cosine(a,b):
    dot=sum(x*y for x,y in zip(a,b))
    return dot/(math.hypot(*a)*math.hypot(*b))
jobs=[
    "Backend developer:build REST APIs in python",
    "Data analyst:write database queries and reports",
    "Graphic designer:create posters and logos",
]
index=[(job,embed(job)) for job in jobs]
query = "I know SQL"
q=embed(query)
ranked=sorted(index,key=lambda item:cosine(q,item[1]),reverse=True)

for job,vector in ranked:
    print(round(cosine(q,vector),3),job)

answer=client.models.generate_content(
    model="gemini-flash-lite-latest",
    contents=f"Using only this job:{ranked[0][0]}\nWhy might it suit someone who says:{query}?",
)
print(answer.text)