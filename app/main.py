from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from starlette.middleware.trustedhost import TrustedHostMiddleware
from app.core.config import validate_settings, settings
from app.routers import auth, system, admin_accounts, academic, materials, teacher, profile, academic_ai, notebooks

validate_settings()
app = FastAPI(title="eSanchalan Learning Path V6 API", version="0.1.0",
              description="Modular FastAPI backend for Learning Path V6")
app.add_middleware(
    TrustedHostMiddleware,
    allowed_hosts=["127.0.0.1", "localhost", "[::1]"],
)


@app.middleware("http")
async def security_response_headers(request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    response.headers["Permissions-Policy"] = "camera=(), microphone=(), geolocation=()"
    response.headers["Cross-Origin-Resource-Policy"] = "same-origin"
    response.headers["Cache-Control"] = "no-store"
    if request.url.scheme == "https":
        response.headers["Strict-Transport-Security"] = "max-age=31536000"
    return response


app.include_router(system.router)
app.include_router(auth.router)
app.include_router(admin_accounts.router)
app.include_router(academic.router)
app.include_router(materials.router)
app.include_router(teacher.router)
app.include_router(profile.router)
app.include_router(academic_ai.router)
app.include_router(notebooks.router)


@app.get("/", include_in_schema=False)
def login_page():
    frontend_file = Path(__file__).resolve().parent.parent / "frontend" / "index.html"
    return HTMLResponse(frontend_file.read_text(encoding="utf-8"))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host=settings.bind_host, port=settings.port, reload=False)