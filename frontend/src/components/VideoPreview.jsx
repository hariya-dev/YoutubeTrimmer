import React from 'react';
import ReactPlayer from 'react-player';
import './VideoPreview.css';

export default function VideoPreview({ url, startTime, endTime }) {
    return (
        <div className="video-preview">
            <h3>Preview</h3>
            <div className="player-wrapper">
                <ReactPlayer
                    url={url}
                    controls
                    width="100%"
                    height="100%"
                    config={{
                        youtube: {
                            playerVars: {
                                start: Math.floor(startTime),
                                end: Math.floor(endTime)
                            }
                        }
                    }}
                />
            </div>
            <p className="preview-note">
                Preview shows selected time range ({Math.floor(startTime)}s - {Math.floor(endTime)}s)
            </p>
        </div>
    );
}
