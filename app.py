import os
from flask import Flask
import psycopg

app = Flask(__name__)

@app.get("/")
def index():
    return "Web stack is running\n"

@app.get("/health")
def health():
    try:
        with psycopg.connect(os.environ["DATABASE_URL"], connect_timeout=3) as conn:
            conn.execute("SELECT 1")
    except psycopg.Error:
        return {"status": "unavailable"}, 503
    return {"status": "ok"}
