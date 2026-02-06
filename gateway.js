const express = require('express');
const { createProxyMiddleware } = require('http-proxy-middleware');

const app = express();
const PORT = process.env.PORT || 3000;

// Log all requests
app.use((req, res, next) => {
    console.log(`[Gateway] ${req.method} ${req.url}`);
    next();
});

// Health check endpoint
app.get('/health', (req, res) => {
    res.status(200).json({ status: 'OK' });
});

// Proxy for Backend API
// Requests to /backend/missions -> http://127.0.0.1:4010/missions
app.use('/backend', createProxyMiddleware({
    target: 'http://127.0.0.1:4010',
    changeOrigin: true,
    pathRewrite: {
        '^/backend': '', // remove base path
    },
}));

// Proxy for Edge API
// Requests to /edge/specs -> http://127.0.0.1:4011/specs
app.use('/edge', createProxyMiddleware({
    target: 'http://127.0.0.1:4011',
    changeOrigin: true,
    pathRewrite: {
        '^/edge': '', // remove base path
    },
}));

app.get('/', (req, res) => {
    res.send(`
    <h1>AeroPulse Mock Gateway</h1>
    <p>Running on Port ${PORT}</p>
    <ul>
        <li>Backend: <a href="/backend/missions">/backend/missions</a></li>
        <li>Edge: <a href="/edge/specs">/edge/specs</a></li>
    </ul>
    `);
});

app.listen(PORT, () => {
    console.log(`
=========================================
   🚀 Mock Gateway Running on Port ${PORT}
=========================================
- Backend: http://localhost:${PORT}/backend
- Edge:    http://localhost:${PORT}/edge
=========================================
    `);
});
