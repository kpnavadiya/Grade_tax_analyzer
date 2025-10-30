from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, JSONResponse
from pathlib import Path
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from app.config import settings
from app.routes.api import router

# BASE_DIR points to the 'app' directory where main.py lives
BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "frontend" / "static"

@asynccontextmanager
async def lifespan(app: FastAPI):
    base_url = f"http://{settings.HOST}:{settings.PORT}"
    print("🚀 Starting application...")
    print(f"Swagger API UI: {base_url}{settings.API_V1_PREFIX}/docs")
    print(f"ReDoc: {base_url}{settings.API_V1_PREFIX}/redoc")
    print(f"OpenAPI JSON: {base_url}{settings.API_V1_PREFIX}/openapi.json")
    print(f"Health Check: {base_url}/health")
    print(f"Root Endpoint: {base_url}/")
    yield
    print("👋 Shutting down application...")

app = FastAPI(
    title=settings.PROJECT_NAME,
    description=settings.DESCRIPTION,
    version=settings.VERSION,
    openapi_url=f"{settings.API_V1_PREFIX}/openapi.json",
    docs_url=f"{settings.API_V1_PREFIX}/docs",
    redoc_url=f"{settings.API_V1_PREFIX}/redoc",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[str(origin) for origin in settings.CORS_ORIGINS],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["*"],
)

# Mount static files directory correctly
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

app.include_router(router, prefix=settings.API_V1_PREFIX)


@app.get("/", response_class=HTMLResponse)
def root():
    index_path = BASE_DIR / "frontend" / "update.html"
    if index_path.exists():
        return index_path.read_text(encoding="utf-8")
    else:
        return {
            "message": f"Welcome to {settings.PROJECT_NAME}",
            "version": settings.VERSION,
            "documentation": f"{settings.API_V1_PREFIX}/docs",
            "health_check": "/health",
        }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": settings.PROJECT_NAME,
        "version": settings.VERSION,
    }


@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    return JSONResponse(
        status_code=500,
        content={
            "detail": "Internal server error",
            "error": str(exc) if settings.DATABASE_ECHO else "An error occurred",
        },
    )


if __name__ == "__main__":
    import uvicorn

    print(f"Starting FastAPI application at http://{settings.HOST}:{settings.PORT}")
    uvicorn.run("app.main:app", host=settings.HOST, port=settings.PORT, reload=True)
