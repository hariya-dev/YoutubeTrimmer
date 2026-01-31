import axios from 'axios';

const API_BASE = '/api';

export const api = {
    async fetchMetadata(url) {
        const response = await axios.post(`${API_BASE}/fetch-metadata`, { url });
        return response.data;
    },

    async processVideo(data) {
        const response = await axios.post(`${API_BASE}/process`, data);
        return response.data;
    },

    async checkJobStatus(jobId) {
        const response = await axios.get(`${API_BASE}/status/${jobId}`);
        return response.data;
    },

    getDownloadUrl(filename) {
        return `${API_BASE}${filename}`;
    }
};
