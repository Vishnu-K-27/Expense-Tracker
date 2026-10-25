"""
Request Logger Middleware
--------------------------
Logs every incoming API request: method, path, status code, and duration.
Enable in settings.py MIDDLEWARE list when needed.
"""
import logging
import time

logger = logging.getLogger("api.requests")


class RequestLoggerMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start    = time.time()
        response = self.get_response(request)
        duration = (time.time() - start) * 1000   # ms

        logger.info(
            "%s %s → %s  (%.1fms)",
            request.method,
            request.path,
            response.status_code,
            duration,
        )
        return response