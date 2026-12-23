import os
import re
from fastapi import FastAPI
from fastapi.responses import FileResponse, PlainTextResponse

BASE = os.path.dirname(os.path.abspath(__file__))
app = FastAPI(title="Desert World")


def _num(name):
    m = re.findall(r"\d+", name)
    return int(m[-1]) if m else 0


def newest(prefix, ext):
    best = None
    try:
        for name in os.listdir(BASE):
            if name.startswith(prefix) and name.endswith(ext):
                if best is None or _num(name) > _num(best):
                    best = name
    except OSError:
        pass
    return best


def html_page(name):
    return FileResponse(
        os.path.join(BASE, name),
        media_type="text/html",
        headers={"Cache-Control": "no-cache"},
    )


@app.get("/health")
def health():
    return {
        "status": "ok",
        "service": "desert-world",
        "game": newest("desert", ".html"),
        "cinematic": newest("cinematic", ".html"),
    }


@app.get("/")
def root():
    name = newest("desert", ".html") or newest("index", ".html")
    if not name:
        return PlainTextResponse("no html", status_code=500)
    return html_page(name)


@app.get("/cinematic")
def cinematic():
    name = newest("cinematic", ".html")
    if not name:
        return PlainTextResponse("no cinematic", status_code=404)
    return html_page(name)


@app.get("/{name}")
def any_file(name: str):
    p = os.path.join(BASE, name)
    if os.path.isfile(p):
        return FileResponse(p, headers={"Cache-Control": "public, max-age=600"})
    return PlainTextResponse("not found", status_code=404)
