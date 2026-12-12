require('dotenv').config();
const { app, server } = require('./app');
const connectDB = require('./config/db');

const required = ['MONGO_URI', 'JWT_SECRET', 'FRONTEND_URL'];
const missing = required.filter((k) => !process.env[k]);
if (missing.length) {
  console.error('Missing required environment variables:', missing.join(', '));
  process.exit(1);
}
if (!process.env.JWT_SECRET || process.env.JWT_SECRET.length < 16) {
  console.error('JWT_SECRET must be at least 16 characters');
  process.exit(1);
}

const PORT = process.env.PORT || 4005;

const start = async () => {
  await connectDB();
  server.listen(PORT, () => {
    console.log(`Server running on port ${PORT}`);
    console.log(`Frontend origin: ${process.env.FRONTEND_URL}`);
  });
};

start();

process.on('unhandledRejection', (err) => {
  console.error('Unhandled Rejection:', err);
  process.exit(1);
});