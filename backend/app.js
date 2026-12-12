const express = require('express');
const http = require('http');
const cors = require('cors');
const cookieParser = require('cookie-parser');
const helmet = require('helmet');
const { Server } = require('socket.io');
const { protect } = require('./middleware/authMiddleware');
const { verifyCsrf } = require('./middleware/csrfMiddleware');
const { apiLimiter } = require('./middleware/rateLimitMiddleware');
const { errorHandler, notFound } = require('./middleware/errorMiddleware');

const authRoutes = require('./routes/authRoutes');
const contactRoutes = require('./routes/contactRoutes');
const sosRoutes = require('./routes/sosRoutes');
const alertRoutes = require('./routes/alertRoutes');
const dashboardRoutes = require('./routes/dashboardRoutes');
const trackRoutes = require('./routes/trackRoutes');

const app = express();
const server = http.createServer(app);

const FRONTEND_URL = process.env.FRONTEND_URL || 'http://localhost:5173';
const configuredFrontendOrigins = FRONTEND_URL.split(',').map((url) => url.trim());
const isAllowedFrontendOrigin = (origin, callback) => {
  const isRenderFrontend = /^https:\/\/women-safety-sos-frontend(?:-[a-z0-9]+)?\.onrender\.com$/i.test(origin || '');
  if (!origin || configuredFrontendOrigins.includes(origin) || isRenderFrontend) {
    return callback(null, true);
  }
  return callback(new Error('Origin is not allowed by CORS'));
};

const io = new Server(server, {
  cors: {
    origin: isAllowedFrontendOrigin,
    credentials: true,
  },
});

// Socket.IO auth
io.use(async (socket, next) => {
  try {
    const cookieHeader = socket.handshake.headers.cookie || '';
    const tokenMatch = cookieHeader.match(/(?:^|; )token=([^;]+)/);
    let token = tokenMatch ? decodeURIComponent(tokenMatch[1]) : null;
    if (!token && socket.handshake.auth && socket.handshake.auth.token) {
      token = socket.handshake.auth.token;
    }
    if (!token) return next(new Error('Unauthorized'));
    const jwt = require('jsonwebtoken');
    const decoded = jwt.verify(token, process.env.JWT_SECRET);
    const User = require('./models/User');
    const user = await User.findById(decoded.id).select('_id');
    if (!user) return next(new Error('Unauthorized'));
    socket.userId = user._id.toString();
    socket.join(`user:${socket.userId}`);
    next();
  } catch (err) {
    next(new Error('Unauthorized'));
  }
});

io.on('connection', (socket) => {
  socket.on('disconnect', () => {});
});

app.set('io', io);

app.use(helmet({ crossOriginResourcePolicy: { policy: 'cross-origin' } }));
app.use(
  cors({
    origin: isAllowedFrontendOrigin,
    credentials: true,
  })
);
app.use(express.json({ limit: '1mb' }));
app.use(express.urlencoded({ extended: true }));
app.use(cookieParser());
app.use(apiLimiter);

// Health check (no auth)
app.get('/api/health', (req, res) => {
  res.json({ success: true, status: 'ok', timestamp: new Date().toISOString() });
});

// CSRF token endpoint (no auth required but sets cookie)
app.use('/api/auth', authRoutes);

// Protected routes
app.use('/api/contacts', contactRoutes);
app.use('/api/sos', sosRoutes);
app.use('/api/alerts', alertRoutes);
app.use('/api/dashboard', dashboardRoutes);
app.use('/api/track', trackRoutes);

app.use(notFound);
app.use(errorHandler);

module.exports = { app, server, io };
