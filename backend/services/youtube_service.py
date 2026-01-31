import yt_dlp
from pathlib import Path
from typing import Dict, List
from config import MAX_VIDEO_DURATION, TEMP_DIR, ALLOWED_QUALITIES
import signal


class YouTubeService:
    @staticmethod
    def fetch_metadata(url: str) -> Dict:
        """Fetch video metadata without downloading"""
        
        # Check if URL is a playlist and extract first video
        if 'list=' in url:
            # For playlist URLs, get first video only
            playlist_ydl_opts = {
                'quiet': True,
                'no_warnings': True,
                'extract_flat': True,
                'timeout': 10,
            }
            try:
                with yt_dlp.YoutubeDL(playlist_ydl_opts) as ydl:
                    playlist_info = ydl.extract_info(url, download=False)
                    if 'entries' in playlist_info and len(playlist_info['entries']) > 0:
                        first_video = playlist_info['entries'][0]
                        if first_video:
                            url = f"https://www.youtube.com/watch?v={first_video['id']}"
            except Exception:
                pass  # Fallback to original URL
        
        ydl_opts = {
            'quiet': True,
            'no_warnings': True,
            'extract_flat': False,
            'timeout': 30,  # Add timeout
        }
        
        def timeout_handler(signum, frame):
            raise TimeoutError("YouTube metadata fetch timed out")
        
        # Set timeout signal for Linux
        signal.signal(signal.SIGALRM, timeout_handler)
        signal.alarm(30)  # 30 second timeout
        
        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)
                
                duration = info.get('duration', 0)
                if duration > MAX_VIDEO_DURATION:
                    raise ValueError(f"Video duration ({duration}s) exceeds maximum allowed ({MAX_VIDEO_DURATION}s / 15 minutes)")
                
                # Get available qualities
                formats = info.get('formats', [])
                qualities = set()
                for fmt in formats:
                    height = fmt.get('height')
                    if height:
                        if height >= 1080:
                            qualities.add('1080p')
                        elif height >= 720:
                            qualities.add('720p')
                        elif height >= 360:
                            qualities.add('360p')
                
                # Ensure at least some quality is available
                available_qualities = sorted(list(qualities & set(ALLOWED_QUALITIES)), 
                                            key=lambda x: int(x[:-1]), reverse=True)
                if not available_qualities:
                    available_qualities = ['720p']  # fallback
                
                return {
                    'title': info.get('title', 'Unknown'),
                    'duration': duration,
                    'thumbnail': info.get('thumbnail', ''),
                    'qualities': available_qualities
                }
        except TimeoutError:
            raise ValueError("Failed to fetch video info: request timed out")
        finally:
            signal.alarm(0)  # Cancel alarm
    
    @staticmethod
    def download_video(url: str, quality: str, output_path: Path) -> str:
        """Download video in specified quality"""
        # Map quality to yt-dlp format selector
        quality_map = {
            '360p': 'bestvideo[height<=360]+bestaudio/best[height<=360]',
            '720p': 'bestvideo[height<=720]+bestaudio/best[height<=720]',
            '1080p': 'bestvideo[height<=1080]+bestaudio/best[height<=1080]',
        }
        
        output_template = str(output_path / '%(id)s.%(ext)s')
        
        ydl_opts = {
            'format': quality_map.get(quality, quality_map['720p']),
            'outtmpl': output_template,
            'quiet': True,
            'no_warnings': True,
            'merge_output_format': 'mp4',
        }
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            video_id = info['id']
            downloaded_file = output_path / f"{video_id}.mp4"
            
            return str(downloaded_file)
