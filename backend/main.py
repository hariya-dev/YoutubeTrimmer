from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from contextlib import asynccontextmanager
from pathlib import Path
from routes import video
from services.cleanup_service import cleanup_service
from config import API_PREFIX, CORS_ORIGINS


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: Start cleanup scheduler
    cleanup_service.start()
    yield
    # Shutdown: Stop cleanup scheduler
    cleanup_service.stop()


app = FastAPI(
    title="YouTube Video Trimmer API",
    description="API for downloading and trimming YouTube videos",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(video.router, prefix=API_PREFIX, tags=["video"])


@app.get("/api")
async def root():
    return {"message": "YouTube Video Trimmer API is running"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}


# Mount static files for production (Docker deployment)
static_dir = Path(__file__).parent / "static"
if static_dir.exists():
    app.mount("/", StaticFiles(directory=str(static_dir), html=True), name="static")
