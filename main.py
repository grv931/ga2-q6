from fastapi import FastAPI, Request
from fastapi.responses import PlainTextResponse
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST
import time
import uuid

app = FastAPI()

startup_time = time.time()
logs = []

# Prometheus counter
http_requests_total = Counter(
    "http_requests_total",
    "Total HTTP requests"
)


@app.middleware("http")
async def metrics_and_logs(request: Request, call_next):
    request_id = str(uuid.uuid4())

    http_requests_total.inc()

    log_entry = {
        "level": "INFO",
        "ts": time.time(),
        "path": request.url.path,
        "request_id": request_id
    }

    logs.append(log_entry)

    response = await call_next(request)
    return response


@app.get("/work")
def work(n: int):
    # Simulate work
    for _ in range(n):
        pass

    return {
        "email": "22f3003274@ds.study.iitm.ac.in",
        "done": n
    }


@app.get("/metrics")
def metrics():
    return PlainTextResponse(
        generate_latest().decode("utf-8"),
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