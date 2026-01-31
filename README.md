# YouTube Video Trimmer

A modern web application for downloading and trimming YouTube videos directly in your browser.

## Features

- **YouTube Video Download** - Download videos in 360p, 720p, or 1080p quality
- **Video Trimming** - Cut videos to specific time ranges
- **Clean UI** - Simple, intuitive interface
- **Docker Support** - Easy deployment with Docker

## Tech Stack

| Category | Technology |
|----------|------------|
| Frontend | React + Vite |
| Backend | FastAPI (Python) |
| Video Processing | FFmpeg + yt-dlp |
| Deployment | Docker |

## Quick Start

### Prerequisites

- [Docker](https://www.docker.com/) & Docker Compose
- [Git](https://git-scm.com/)

### Installation

```bash
# Clone repository
git clone https://github.com/yourusername/youtube-trimmer.git
cd youtube-trimmer

# Start with Docker
docker-compose up -d

# Access at http://localhost:3000
```

### Manual Setup

```bash
# Backend
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload

# Frontend (separate terminal)
cd frontend
npm install
npm run dev
```

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `MAX_VIDEO_DURATION` | 900 | Max video duration in seconds (15 min) |
| `CLEANUP_INTERVAL_MINUTES` | 10 | Auto cleanup interval |
| `FILE_MAX_AGE_HOURS` | 1 | Temp file retention time |

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/videos/metadata` | Get video info |
| POST | `/api/videos/process` | Download & trim video |
| GET | `/api/videos/download/{filename}` | Download result |
| GET | `/health` | Health check |

## License

MIT
