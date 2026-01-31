import React, { useState, useEffect } from 'react';
import { api } from '../services/api';
import './ProcessButton.css';

export default function ProcessButton({ url, quality, startTime, endTime, disabled }) {
    const [processing, setProcessing] = useState(false);
    const [jobId, setJobId] = useState(null);
    const [status, setStatus] = useState(null);
    const [error, setError] = useState(null);

    useEffect(() => {
        if (!jobId) return;

        const interval = setInterval(async () => {
            try {
                const jobStatus = await api.checkJobStatus(jobId);
                setStatus(jobStatus);

                if (jobStatus.status === 'completed' || jobStatus.status === 'failed') {
                    clearInterval(interval);
                    setProcessing(false);
                    if (jobStatus.status === 'failed') {
                        setError(jobStatus.error);
                    }
                }
            } catch (err) {
                console.error('Error checking job status:', err);
            }
        }, 2000);

        return () => clearInterval(interval);
    }, [jobId]);

    const handleProcess = async () => {
        setProcessing(true);
        setError(null);
        setStatus(null);

        try {
            const response = await api.processVideo({
                url,
                quality,
                start_time: startTime,
                end_time: endTime
            });

            setJobId(response.job_id);
        } catch (err) {
            setError(err.response?.data?.detail || 'Failed to start processing');
            setProcessing(false);
        }
    };

    const handleDownload = () => {
        if (!status?.download_url) return;

        // Direct download - better for large files
        // Create hidden link and click
        const link = document.createElement('a');
        link.href = status.download_url;
        link.download = 'trimmed_video.mp4';
        link.style.display = 'none';
        document.body.appendChild(link);
        link.click();

        // Cleanup after a delay
        setTimeout(() => {
            document.body.removeChild(link);
        }, 100);
    };

    const handleReset = () => {
        setProcessing(false);
        setJobId(null);
        setStatus(null);
        setError(null);
    };

    return (
        <div className="process-button">
            {!processing && !status && (
                <button onClick={handleProcess} disabled={disabled} className="process-btn">
                    🎬 Download & Trim Video
                </button>
            )}

            {processing && status && (
                <div className="status-panel">
                    <div className="status-header">
                        <span className="status-text">
                            {status.status === 'downloading' && '⬇️ Downloading...'}
                            {status.status === 'processing' && '✂️ Trimming...'}
                            {status.status === 'queued' && '⏳ In Queue...'}
                        </span>
                        <span className="progress-text">{status.progress}%</span>
                    </div>
                    <div className="progress-bar">
                        <div className="progress-fill" style={{ width: `${status.progress}%` }}></div>
                    </div>
                </div>
            )}

            {status?.status === 'completed' && (
                <div className="completed-panel">
                    <div className="success-message">✅ Video trimmed successfully!</div>
                    <button onClick={handleDownload} className="download-btn">
                        ⬇️ Download Trimmed Video (MP4)
                    </button>
                    <p className="download-note">
                        Click button to download. For large files, this may take a moment.
                    </p>
                    <button onClick={handleReset} className="reset-btn">
                        Process Another Video
                    </button>
                </div>
            )}

            {error && (
                <div className="error-panel">
                    <p className="error-message">❌ Error: {error}</p>
                    <button onClick={handleReset} className="retry-btn">
                        Try Again
                    </button>
                </div>
            )}
        </div>
    );
}
