import React from 'react';
import './VideoInfo.css';

export default function VideoInfo({ metadata, selectedQuality, onQualityChange }) {
    const formatDuration = (seconds) => {
        const mins = Math.floor(seconds / 60);
        const secs = Math.floor(seconds % 60);
        return `${mins}:${secs.toString().padStart(2, '0')}`;
    };

    return (
        <div className="video-info">
            <img src={metadata.thumbnail} alt={metadata.title} className="thumbnail" />
            <div className="info-content">
                <h2>{metadata.title}</h2>
                <p className="duration">Duration: {formatDuration(metadata.duration)}</p>
                <div className="quality-selector">
                    <label>Quality:</label>
                    <select value={selectedQuality} onChange={(e) => onQualityChange(e.target.value)}>
                        {metadata.qualities.map(q => (
                            <option key={q} value={q}>{q}</option>
                        ))}
                    </select>
                </div>
            </div>
        </div>
    );
}
