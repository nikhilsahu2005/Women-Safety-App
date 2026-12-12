# Women Safety SOS Alert System

A complete MERN stack application for emergency SOS alerts.

## Tech Stack
- Frontend: React, Vite, Tailwind CSS
- Backend: Node.js, Express.js
- Database: MongoDB (Mongoose)
- Real-time: Socket.IO
- Email: Nodemailer

## Prerequisites
- Node.js 18+
- MongoDB (local or Atlas)
- SMTP credentials (optional, for email delivery)

## Setup

### Backend
```bash
cd backend
cp .env.example .env
# Edit .env with your MONGO_URI, JWT_SECRET, FRONTEND_URL, SMTP_* values
npm install
npm run dev
```
Backend runs on http://localhost:4005

### Frontend
```bash
cd frontend
cp .env.example .env
npm install
npm run dev
```
Frontend runs on http://localhost:5173

## Environment Variables

### Backend (.env)
- PORT
- NODE_ENV
- MONGO_URI
- JWT_SECRET
- FRONTEND_URL
- SMTP_HOST, SMTP_PORT, SMTP_SECURE, SMTP_USER, SMTP_PASS, EMAIL_FROM
- CSRF_SECRET

### Frontend (.env)
- VITE_API_URL

## MongoDB
- Local: mongodb://127.0.0.1:27017/women_safety_sos
- Atlas: use your connection string and configure network access.

## Deploy to Render
This repository includes a Render Blueprint (`render.yaml`) for the API and Vite frontend. In Render, create a new Blueprint from this GitHub repository and provide the `MONGO_URI` value when prompted. Use a MongoDB Atlas connection string and allow Render to connect in the Atlas network settings. Render generates the JWT secret and wires the frontend/API URLs automatically. Configure SMTP and Twilio environment variables in the API service if you want email or SMS notifications.

## API Endpoints
See backend routes: /api/auth, /api/contacts, /api/sos, /api/alerts, /api/dashboard, /api/health.

## Security Notes
- Passwords hashed with bcrypt.
- JWT in HttpOnly cookie.
- CSRF double-submit token.
- Ownership checks on contacts/alerts.
- Rate limiting on auth and SOS.

## Limitations
- Email delivery requires valid SMTP configuration. Without it, SOS records are saved but notifications are marked failed.
- SMS is not implemented.
- Browser geolocation requires HTTPS in production (localhost OK for dev).
