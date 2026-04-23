import time
import redis
from fastapi import HTTPException, Request

r = redis.Redis(host="localhost", port=6379, db=0, decode_responses=True)

WINDOW = 60  # секунд


def get_key(request: Request, user: str | None):
    if user:
        return f"user:{user}"
    return f"anon:{request.client.host}"


def rate_limiter(request: Request, user: str | None = None):
    key = get_key(request, user)

    limit = 10 if user else 2

    current = r.get(key)

    if current is None:
        r.set(key, 1, ex=WINDOW)
        return

    if int(current) >= limit:
        raise HTTPException(status_code=429, detail="Too many requests")

    r.incr(key)