import React, { useState } from 'react';
import './URLInput.css';

export default function URLInput({ onFetch, loading }) {
    const [url, setUrl] = useState('');

    const handleSubmit = (e) => {
        e.preventDefault();
        if (url.trim()) {
            onFetch(url);
        }
    };

    return (
        <form className="url-input" onSubmit={handleSubmit}>
            <input
                type="text"
                placeholder="Paste YouTube or Facebook video URL..."
                value={url}
                onChange={(e) => setUrl(e.target.value)}
                disabled={loading}
            />
            <button type="submit" disabled={loading || !url.trim()}>
                {loading ? 'Loading...' : 'Fetch Info'}
            </button>
        </form>
    );
}
