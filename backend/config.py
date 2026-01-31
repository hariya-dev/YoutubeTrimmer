import os
from pathlib import Path

# Directories
BASE_DIR = Path(__file__).parent
TEMP_DIR = BASE_DIR.parent / "temp_videos"
TEMP_DIR.mkdir(exist_ok=True)

# Video constraints
MAX_VIDEO_DURATION = 3600  # 60 minutes (1 hour) in seconds
ALLOWED_QUALITIES = ["360p", "720p", "1080p"]
DEFAULT_QUALITY = "720p"

# Cleanup settings
CLEANUP_INTERVAL_MINUTES = 10
FILE_MAX_AGE_HOURS = 1

# API settings
API_PREFIX = "/api"
CORS_ORIGINS = ["http://localhost:3000", "http://localhost:5173"]

# Job tracking (in-memory for MVP)
jobs = {}
