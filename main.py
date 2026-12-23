import os
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

BASE = os.path.dirname(os.path.abspath(__file__))

app = FastAPI(title="Forest World")

@app.get("/health")
def health():
    return {"status": "ok", "service": "forest-world"}

app.mount("/", StaticFiles(directory=BASE, html=True), name="root")
