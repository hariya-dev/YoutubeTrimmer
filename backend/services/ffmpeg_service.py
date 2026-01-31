import ffmpeg
from pathlib import Path
import uuid


class FFmpegService:
    @staticmethod
    def trim_video(input_path: str, start_time: float, end_time: float, output_path: Path) -> str:
        """
        Trim video using FFmpeg with fast seeking.
        Uses -ss before -i for fast seeking and -c copy to avoid re-encoding when possible.
        """
        duration = end_time - start_time
        output_filename = f"trimmed_{uuid.uuid4().hex[:8]}.mp4"
        output_file = output_path / output_filename
        
        try:
            # Strategy: Copy video (fast) but re-encode audio to AAC (MP4 compatible)
            # YouTube often uses Opus audio which is NOT compatible with MP4 container
            (
                ffmpeg
                .input(input_path, ss=start_time, t=duration)
                .output(
                    str(output_file),
                    vcodec='copy',          # Copy video stream (fast, no quality loss)
                    acodec='aac',           # Re-encode audio to AAC (MP4 compatible!)
                    audio_bitrate='192k',   # Good audio quality
                    strict='experimental',  # Allow experimental AAC encoder
                    f='mp4'
                )
                .overwrite_output()
                .run(quiet=True, capture_stderr=True)
            )
        except ffmpeg.Error as e:
            # If codec copy fails (e.g., seeking issues), fall back to re-encoding
            print(f"Codec copy failed, re-encoding: {e.stderr.decode()}")
            (
                ffmpeg
                .input(input_path, ss=start_time, t=duration)
                .output(
                    str(output_file),
                    vcodec='libx264',   # Re-encode video with H.264
                    acodec='aac',       # Re-encode audio with AAC
                    audio_bitrate='128k',  # Audio quality
                    f='mp4'
                )
                .overwrite_output()
                .run(quiet=True)
            )
        
        return output_filename
