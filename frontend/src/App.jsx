import React, { useState } from 'react';
import { api } from './services/api';
import LegalDisclaimer from './components/LegalDisclaimer';
import URLInput from './components/URLInput';
import VideoInfo from './components/VideoInfo';
import TimeRangeSelector from './components/TimeRangeSelector';
import VideoPreview from './components/VideoPreview';
import ProcessButton from './components/ProcessButton';
import './App.css';

function App() {
    const [url, setUrl] = useState('');
    const [metadata, setMetadata] = useState(null);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState(null);

    const [selectedQuality, setSelectedQuality] = useState('720p');
    const [startTime, setStartTime] = useState(0);
    const [endTime, setEndTime] = useState(0);

    const handleFetchMetadata = async (videoUrl) => {
        setLoading(true);
        setError(null);
        setMetadata(null);

        try {
            const data = await api.fetchMetadata(videoUrl);
            setMetadata(data);
            setUrl(videoUrl);
            setStartTime(0);
            setEndTime(data.duration);
            setSelectedQuality(data.qualities[0] || '720p');
        } catch (err) {
            setError(err.response?.data?.detail || 'Failed to fetch video metadata');
        } finally {
            setLoading(false);
        }
    };

    const handleTimeChange = (start, end) => {
        setStartTime(Math.max(0, Math.min(start, end - 1)));
        setEndTime(Math.min(metadata.duration, Math.max(end, start + 1)));
    };

    return (
        <div className="app">
            <div className="container">
                <header>
                    <h1>✂️ Video Trimmer</h1>
                    <p className="subtitle">Download and trim videos from YouTube & Facebook</p>
                </header>

                <LegalDisclaimer />

                <URLInput onFetch={handleFetchMetadata} loading={loading} />

                {error && (
                    <div className="error-banner">
                        <span className="error-icon">❌</span>
                        <p>{error}</p>
                    </div>
                )}

                {metadata && (
                    <>
                        <VideoInfo
                            metadata={metadata}
                            selectedQuality={selectedQuality}
                            onQualityChange={setSelectedQuality}
                        />

                        <TimeRangeSelector
                            duration={metadata.duration}
                            startTime={startTime}
                            endTime={endTime}
                            onChange={handleTimeChange}
                        />

                        <VideoPreview
                            url={url}
                            startTime={startTime}
                            endTime={endTime}
                        />

                        <ProcessButton
                            url={url}
                            quality={selectedQuality}
                            startTime={startTime}
                            endTime={endTime}
                            disabled={!metadata}
                        />
                    </>
                )}

                <footer>
                    <div className="dev-credit">
                        Developed by <span className="dev-name">Trần Đức Hải</span> (hariya)
                    </div>
                    <p>
                        <a href="https://github.com/hariya" target="_blank" rel="noopener noreferrer">
                            GitHub
                        </a>
                        {' • '}
                        YouTube & Facebook support only • Educational purposes
                    </p>
                </footer>
            </div>
        </div>
    );
}

export default App;
