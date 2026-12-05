import sqlite3

connection = sqlite3.connect("job_database.db")
sql_injector = connection.cursor()
sql_injector.execute("""
        CREATE TABLE IF NOT EXISTS applications(
        Id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        company TEXT,
        title TEXT,
        status TEXT
        )
    """)
sql_injector.execute(
      "INSERT INTO applications (name, company, title, status) VALUES (?,?,?,?)", ("Sinha", "Elip","intern","applied")
    )
connection.commit()
sql_injector.execute(
      "SELECT * FROM applications WHERE company = ?",("Elip",)
    )
print(sql_injector.fetchall())

sql_injector.execute(
    "UPDATE applications SET status = ? WHERE Id = ?",("interview",1)
)
connection.commit()
sql_injector.execute(
      "DELETE FROM applications WHERE Id = ?",(1,)
    )
connection.commit()
connection.close()

           