import os
import time
from pathlib import Path
from datetime import datetime, timedelta
from apscheduler.schedulers.background import BackgroundScheduler
from config import TEMP_DIR, FILE_MAX_AGE_HOURS, CLEANUP_INTERVAL_MINUTES


class CleanupService:
    def __init__(self):
        self.scheduler = BackgroundScheduler()
    
    def cleanup_old_files(self):
        """Delete files older than FILE_MAX_AGE_HOURS"""
        now = time.time()
        max_age_seconds = FILE_MAX_AGE_HOURS * 3600
        deleted_count = 0
        
        for file_path in TEMP_DIR.glob('*'):
            if file_path.is_file():
                file_age = now - file_path.stat().st_mtime
                if file_age > max_age_seconds:
                    try:
                        file_path.unlink()
                        deleted_count += 1
                        print(f"Deleted old file: {file_path.name}")
                    except Exception as e:
                        print(f"Failed to delete {file_path.name}: {e}")
        
        if deleted_count > 0:
            print(f"Cleanup complete: {deleted_count} files deleted")
    
    def start(self):
        """Start the cleanup scheduler"""
        self.scheduler.add_job(
            self.cleanup_old_files,
            'interval',
            minutes=CLEANUP_INTERVAL_MINUTES,
            id='cleanup_job'
        )
        self.scheduler.start()
        print(f"Cleanup scheduler started (runs every {CLEANUP_INTERVAL_MINUTES} minutes)")
    
    def stop(self):
        """Stop the cleanup scheduler"""
        self.scheduler.shutdown()
        print("Cleanup scheduler stopped")


# Singleton instance
cleanup_service = CleanupService()
