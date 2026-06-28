from fastapi import FastAPI, Request
from fastapi.responses import PlainTextResponse
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST
import time
import uuid

app = FastAPI()

startup_time = time.time()
logs = []

http_requests_total = Counter(
    "http_requests_total",
    "Total HTTP requests"
)

@app.middleware("http")
async def middleware(request: Request, call_next):
    http_requests_total.inc()

    logs.append({
        "level": "INFO",
        "ts": time.time(),
        "path": request.url.path,
        "request_id": str(uuid.uuid4())
    })

    response = await call_next(request)
    return response


@app.get("/work")
def work(n: int):
    return {
        "email": "22f3003274@ds.study.iitm.ac.in",
        "done": n
    }


@app.get("/metrics")
def metrics():
    return PlainTextResponse(
        generate_latest().decode(),
        media_type=CONTENT_TYPE_LATEST
    )


@app.get("/healthz")
def healthz():
    return {
        "status": "ok",
        "uptime_s": time.time() - startup_time
    }


@app.get("/logs/tail")
def tail(limit: int = 10):
    return logs[-limit:]