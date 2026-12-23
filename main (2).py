import os
from fastapi import FastAPI
from fastapi.responses import FileResponse, PlainTextResponse
from fastapi.staticfiles import StaticFiles

BASE = os.path.dirname(os.path.abspath(__file__))
app = FastAPI(title="Forest World")

ASSETS = {
    "ground_diff.jpg": "image/jpeg",
    "ground_nor.jpg": "image/jpeg",
    "char.glb": "model/gltf-binary",
    "env.hdr": "application/octet-stream",
    "boulder.glb": "model/gltf-binary",
    "trunk.glb": "model/gltf-binary",
}

@app.get("/health")
def health():
    return {"status": "ok", "service": "forest-world"}

def find_index():
    for name in ("desert.html", "index.html", "index (2).html", "index (3).html"):
        path = os.path.join(BASE, name)
        if os.path.exists(path):
            return path
    for name in sorted(os.listdir(BASE)):
        if name.startswith("index") and name.endswith(".html"):
            return os.path.join(BASE, name)
    return None

@app.get("/")
def root():
    path = find_index()
    if not path:
        return PlainTextResponse("index.html missing", status_code=500)
    return FileResponse(path, media_type="text/html", headers={"Cache-Control": "no-cache"})

@app.get("/app.js")
def app_js():
    def ver(f):
        import re as _re
        m = _re.search(r"app(?:-v(\d+))?\.js$", f)
        return int(m.group(1)) if (m and m.group(1)) else 0
    cands = sorted([f for f in os.listdir(BASE) if f.startswith("app") and f.endswith(".js")],
                   key=lambda f: (ver(f), os.path.getmtime(os.path.join(BASE, f))))
    if not cands:
        return PlainTextResponse("bundle missing", status_code=404)
    return FileResponse(os.path.join(BASE, cands[-1]), media_type="application/javascript",
                        headers={"Cache-Control": "no-cache"})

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
