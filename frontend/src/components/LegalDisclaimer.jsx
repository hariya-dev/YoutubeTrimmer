import React from 'react';
import './LegalDisclaimer.css';

export default function LegalDisclaimer() {
    return (
        <div className="disclaimer">
            <span className="disclaimer-icon">⚠️</span>
            <p>
                <strong>Educational Use Only:</strong> Downloading videos from YouTube and Facebook may violate their Terms of Service.
                Use responsibly for personal backups and educational purposes only.
            </p>
        </div>
    );
}
