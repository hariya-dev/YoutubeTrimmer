from pydantic import BaseModel, HttpUrl, field_validator
from typing import Optional, List


class FetchMetadataRequest(BaseModel):
    url: str

    @field_validator("url")
    @classmethod
    def validate_video_url(cls, v: str) -> str:
        # Support only tested and working platforms
        supported_platforms = [
            "youtube.com", "youtu.be",           # YouTube
            "facebook.com", "fb.watch",          # Facebook
        ]
        
        if not any(platform in v.lower() for platform in supported_platforms):
            raise ValueError("URL must be from YouTube or Facebook. Other platforms are currently not supported.")
        return v


class VideoMetadata(BaseModel):
    title: str
    duration: float  # in seconds
    thumbnail: str
    qualities: List[str]


class ProcessVideoRequest(BaseModel):
    url: str
    quality: str
    start_time: float  # in seconds
    end_time: float  # in seconds

    @field_validator("quality")
    @classmethod
    def validate_quality(cls, v: str) -> str:
        allowed = ["360p", "720p", "1080p"]
        if v not in allowed:
            raise ValueError(f"Quality must be one of {allowed}")
        return v

    @field_validator("end_time")
    @classmethod
    def validate_end_time(cls, v: float, info) -> float:
        start_time = info.data.get("start_time", 0)
        if v <= start_time:
            raise ValueError("end_time must be greater than start_time")
        return v


class JobResponse(BaseModel):
    job_id: str
    status: str


class JobStatus(BaseModel):
    status: str  # "processing" | "completed" | "failed"
    progress: int  # 0-100
    download_url: Optional[str] = None
    error: Optional[str] = None
