from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.errors import APIError
from app.routers import preferences

app = FastAPI(
    title="Notification Preferences API",
    description="Multi-tenant notification preferences management",
    version="1.0.0",
)


@app.exception_handler(APIError)
def handle_api_error(request: Request, exc: APIError):
    return JSONResponse(status_code=exc.status_code, content={"detail": exc.detail})

app.include_router(preferences.router, prefix="/api/v1")


@app.get("/health")
def health_check():
    return {"status": "ok"}
