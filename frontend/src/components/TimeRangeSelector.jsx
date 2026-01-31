import React from 'react';
import './TimeRangeSelector.css';

export default function TimeRangeSelector({ duration, startTime, endTime, onChange }) {
    const formatTime = (seconds) => {
        const mins = Math.floor(seconds / 60);
        const secs = Math.floor(seconds % 60);
        return `${mins}:${secs.toString().padStart(2, '0')}`;
    };

    return (
        <div className="time-range-selector">
            <h3>Select Time Range</h3>
            <div className="timeline">
                <div className="time-inputs">
                    <div className="time-input-group">
                        <label>Start Time</label>
                        <input
                            type="number"
                            min="0"
                            max={endTime - 1}
                            step="1"
                            value={Math.floor(startTime)}
                            onChange={(e) => onChange(Number(e.target.value), endTime)}
                        />
                        <span className="time-display">{formatTime(startTime)}</span>
                    </div>
                    <div className="time-input-group">
                        <label>End Time</label>
                        <input
                            type="number"
                            min={startTime + 1}
                            max={duration}
                            step="1"
                            value={Math.floor(endTime)}
                            onChange={(e) => onChange(startTime, Number(e.target.value))}
                        />
                        <span className="time-display">{formatTime(endTime)}</span>
                    </div>
                </div>
                <div className="range-sliders">
                    <input
                        type="range"
                        min="0"
                        max={duration}
                        step="1"
                        value={startTime}
                        onChange={(e) => onChange(Number(e.target.value), endTime)}
                        className="slider start-slider"
                    />
                    <input
                        type="range"
                        min="0"
                        max={duration}
                        step="1"
                        value={endTime}
                        onChange={(e) => onChange(startTime, Number(e.target.value))}
                        className="slider end-slider"
                    />
                </div>
                <div className="duration-info">
                    Selected duration: {formatTime(endTime - startTime)}
                </div>
            </div>
        </div>
    );
}
