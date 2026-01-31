from fastapi import APIRouter, HTTPException, BackgroundTasks
from fastapi.responses import FileResponse
import uuid
from pathlib import Path
from models.schemas import (
    FetchMetadataRequest,
    VideoMetadata,
    ProcessVideoRequest,
    JobResponse,
    JobStatus
)
from services.youtube_service import YouTubeService
from services.ffmpeg_service import FFmpegService
from config import TEMP_DIR, jobs

router = APIRouter()
youtube_service = YouTubeService()
ffmpeg_service = FFmpegService()


@router.post("/fetch-metadata", response_model=VideoMetadata)
async def fetch_metadata(request: FetchMetadataRequest):
    """Fetch YouTube video metadata without downloading"""
    try:
        metadata = youtube_service.fetch_metadata(request.url)
        return VideoMetadata(**metadata)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch metadata: {str(e)}")


async def process_video_task(job_id: str, url: str, quality: str, start_time: float, end_time: float):
    """Background task to download and trim video"""
    try:
        jobs[job_id] = {"status": "downloading", "progress": 10}
        
        # Download video
        downloaded_file = youtube_service.download_video(url, quality, TEMP_DIR)
        jobs[job_id] = {"status": "processing", "progress": 50}
        
        # Trim video
        output_filename = ffmpeg_service.trim_video(downloaded_file, start_time, end_time, TEMP_DIR)
        jobs[job_id] = {"status": "completed", "progress": 100, "download_url": f"/api/download/{output_filename}"}
        
        # Clean up original downloaded file
        Path(downloaded_file).unlink(missing_ok=True)
        
    except Exception as e:
        jobs[job_id] = {"status": "failed", "progress": 0, "error": str(e)}


@router.post("/process", response_model=JobResponse)
async def process_video(request: ProcessVideoRequest, background_tasks: BackgroundTasks):
    """Start video processing job (download + trim)"""
    job_id = str(uuid.uuid4())
    jobs[job_id] = {"status": "queued", "progress": 0}
    
    background_tasks.add_task(
        process_video_task,
        job_id,
        request.url,
        request.quality,
        request.start_time,
        request.end_time
    )
    
    return JobResponse(job_id=job_id, status="queued")


@router.get("/status/{job_id}", response_model=JobStatus)
async def get_job_status(job_id: str):
    """Check job processing status"""
    if job_id not in jobs:
        raise HTTPException(status_code=404, detail="Job not found")
    
    job_data = jobs[job_id]
    return JobStatus(
        status=job_data["status"],
        progress=job_data["progress"],
        download_url=job_data.get("download_url"),
        error=job_data.get("error")
    )


@router.get("/download/{filename}")
async def download_file(filename: str):
    """Serve trimmed video file"""
    file_path = TEMP_DIR / filename
    
    if not file_path.exists():
        raise HTTPException(status_code=404, detail="File not found")
    
    return FileResponse(
        path=file_path,
        filename="trimmed_video.mp4",  # Friendly filename
        media_type="video/mp4",
        headers={"Content-Disposition": "attachment; filename=trimmed_video.mp4"}
    )
