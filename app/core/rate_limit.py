from aiolimiter import AsyncLimiter
from starlette.requests import Request
from starlette.responses import Response
from starlette.middleware.base import BaseHTTPMiddleware


class RateLimitMiddleware(BaseHTTPMiddleware):
    def __init__(self, app, rate_per_minute: int = 120):
        super().__init__(app)
        # Allow N requests per minute per process (simple MVP)
        self._limiter = AsyncLimiter(rate_per_minute, time_period=60)

    async def dispatch(self, request: Request, call_next):
        async with self._limiter:
            response: Response = await call_next(request)
            return response
