
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from urllib.parse import urlparse
from uuid import uuid4

app = FastAPI(
    title="ClipGenius AI Backend",
    description="Backend API for ClipGenius AI",
    version="1.0.0"
)

# Allow the frontend to connect during development.
# Restrict this to your actual app domain before production.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


class VideoRequest(BaseModel):
    youtube_url: str


@app.get("/")
def home():
    return {
        "app": "ClipGenius AI",
        "status": "online",
        "message": "Backend is running!"
    }


@app.get("/api/health")
def health():
    return {
        "status": "healthy",
        "app": "ClipGenius AI",
        "version": "1.0.0"
    }


@app.post("/api/process")
def process_video(request: VideoRequest):

    video_url = request.youtube_url.strip()

    if not video_url:
        raise HTTPException(
            status_code=400,
            detail="Please provide a YouTube URL."
        )

    parsed = urlparse(video_url)
    host = (parsed.hostname or "").lower()

    allowed_hosts = {
        "youtube.com",
        "www.youtube.com",
        "m.youtube.com",
        "youtu.be",
        "www.youtu.be"
    }

    if parsed.scheme != "https" or host not in allowed_hosts:
        raise HTTPException(
            status_code=400,
            detail="Please provide a valid HTTPS YouTube URL."
        )

    job_id = str(uuid4())

    # Video processing will be added in the next stage.
    return {
        "success": True,
        "job_id": job_id,
        "status": "received",
        "youtube_url": video_url,
        "message": "Video URL received successfully.",
        "next_step": "Video processing engine is not installed yet."
    }


@app.get("/api/status/{job_id}")
def job_status(job_id: str):
    return {
        "job_id": job_id,
        "status": "received",
        "message": "Video processing has not started yet."
          }
  
