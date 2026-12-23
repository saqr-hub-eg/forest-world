import os
from fastapi import FastAPI
from fastapi.responses import FileResponse, PlainTextResponse

BASE = os.path.dirname(os.path.abspath(__file__))
app = FastAPI(title="Desert Fight")

@app.get("/health")
def health():
      return {"status": "ok", "service": "desert-fight"}

@app.get("/")
def root():
      for name in ("desert.html", "index.html"):
                p = os.path.join(BASE, name)
                if os.path.isfile(p):
                              return FileResponse(p, media_type="text/html", headers={"Cache-Control": "no-cache"})
                      return PlainTextResponse("no html", status_code=500)

  @app.get("/{name}")
def any_file(name: str):
      p = os.path.join(BASE, name)
      if os.path.isfile(p):
                return FileResponse(p, headers={"Cache-Control": "public, max-age=600"})
            return PlainTextResponse("not found", status_code=404)
