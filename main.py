import os
from fastapi import FastAPI
from fastapi.responses import FileResponse, PlainTextResponse
from fastapi.staticfiles import StaticFiles

BASE = os.path.dirname(os.path.abspath(__file__))
app = FastAPI(title="Forest World")

ASSETS = {
    "app.js": "application/javascript",
    "char.glb": "model/gltf-binary",
    "env.hdr": "application/octet-stream",
    "boulder.glb": "model/gltf-binary",
    "trunk.glb": "model/gltf-binary",
}

@app.get("/health")
def health():
    return {"status": "ok", "service": "forest-world"}

@app.get("/")
def root():
    return FileResponse(os.path.join(BASE, "index.html"), media_type="text/html", headers={"Cache-Control": "no-cache"})

@app.get("/index.html")
def index_html():
    return root()

for name, mime in ASSETS.items():
    def make(n=name, m=mime):
        def handler():
            path = os.path.join(BASE, n)
            if not os.path.exists(path):
                return PlainTextResponse("missing " + n, status_code=404)
            return FileResponse(path, media_type=m, headers={"Cache-Control": "public, max-age=3600"})
        return handler
    app.get("/" + name)(make())

@app.get("/debug/files")
def debug_files():
    return {"files": sorted(os.listdir(BASE))}
