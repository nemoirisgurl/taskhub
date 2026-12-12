import secrets
import time
from collections import defaultdict, deque
from fastapi import Header, Query, HTTPException, Request, status

API_KEY = "X-API-KEY"
WAIT_TIME = 60  # seconds
MAX_REQUESTS = 10

_hits: dict[str, deque[float]] = defaultdict(deque)

async def rate_limit(request: Request):
    ip = request.client.host if request.client else "unknown"
    now = time.monotonic()
    hits = _hits[ip]

    # ทิ้งเวลาของ request ที่เก่าเกินช่วงนับ
    while hits and now - hits[0] > WAIT_TIME:
        hits.popleft()

    if len(hits) >= MAX_REQUESTS:
        retry_after = int(WAIT_TIME - (now - hits[0])) + 1
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail="Too many requests",
            headers={"Retry-After": str(retry_after)},
        )

    hits.append(now)

def pagination(skip: int = Query(0, ge=0), limit: int = Query(20, ge=20, le=100)) -> dict:
    return {"skip": skip, "limit": limit}

def verify_api_key(x_api_key: str = Header(default=None)):
    if x_api_key is None or not secrets.compare_digest(x_api_key, API_KEY):
        raise HTTPException(status_code=401, detail="Invalid or missing API Key")
    