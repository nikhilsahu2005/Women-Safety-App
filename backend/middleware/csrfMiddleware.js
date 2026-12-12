const crypto = require('crypto');

const CSRF_COOKIE = 'csrfToken';

const generateCsrfToken = () => crypto.randomBytes(32).toString('hex');

const setCsrfCookie = (res, token) => {
  res.cookie(CSRF_COOKIE, token, {
    httpOnly: false,
    secure: process.env.NODE_ENV === 'production',
    sameSite: process.env.NODE_ENV === 'production' ? 'none' : 'lax',
    path: '/',
  });
};

const verifyCsrf = (req, res, next) => {
  const method = req.method.toUpperCase();
  if (['GET', 'HEAD', 'OPTIONS'].includes(method)) return next();
  const cookieToken = req.cookies && req.cookies[CSRF_COOKIE];
  const headerToken = req.headers['x-csrf-token'];
  if (!cookieToken || !headerToken || cookieToken !== headerToken) {
    return res.status(403).json({ success: false, message: 'Invalid CSRF token' });
  }
  next();
};

module.exports = { generateCsrfToken, setCsrfCookie, verifyCsrf, CSRF_COOKIE };