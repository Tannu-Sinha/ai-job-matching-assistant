from fastapi import FastAPI
from pydantic import BaseModel

j_app = FastAPI()
@j_app.get("/")
def welcome():
    return{"message":"welcome to job tracker"}
import sqlite3
def connection():
    con = sqlite3.connect("job_database.db")
    con.row_factory = sqlite3.Row
    return con
@j_app.get("/applications")
def show_applications():
    con = connection()
    cur = con.cursor()
    cur.execute("SELECT * FROM applications")
    rows = cur.fetchall()
    con.close()
    return[dict(row) for row in rows]
class Application(BaseModel):
    name: str
    company:  str
    title: str
    status: str
@j_app.post("/applications")
def add_application(app_data: Application):
    con = connection()
    cur = con.cursor()
    cur.execute(
            "INSERT INTO applications (name, company, title, status) VALUES (?,?,?,?)",
            (app_data.name, app_data.company, app_data.title, app_data.status)
        )
    con.commit()
    new_id = cur.lastrowid

    con.close()
    return{"Id": new_id, "message":"application added"}
    

