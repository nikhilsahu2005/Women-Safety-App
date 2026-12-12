const jwt = require('jsonwebtoken');
const User = require('../models/User');
const { generateCsrfToken, setCsrfCookie } = require('../middleware/csrfMiddleware');

const cookieOptions = () => ({
  httpOnly: true,
  secure: process.env.NODE_ENV === 'production',
  sameSite: process.env.NODE_ENV === 'production' ? 'none' : 'lax',
  maxAge: 7 * 24 * 60 * 60 * 1000,
  path: '/',
});

const signToken = (user) => {
  return jwt.sign({ id: user._id }, process.env.JWT_SECRET, { expiresIn: '7d' });
};

const setAuthCookie = (res, token) => {
  res.cookie('token', token, cookieOptions());
};

exports.register = async (req, res, next) => {
  try {
    const { name, email, phone, password, confirmPassword } = req.body;
    if (!name || !email || !phone || !password || !confirmPassword) {
      return res.status(400).json({ success: false, message: 'All fields are required' });
    }
    if (password !== confirmPassword) {
      return res.status(400).json({ success: false, message: 'Passwords do not match' });
    }
    const existing = await User.findOne({ email: email.toLowerCase().trim() });
    if (existing) {
      return res.status(409).json({ success: false, message: 'Email already registered' });
    }
    const user = await User.create({ name, email, phone, password });
    const token = signToken(user);
    setAuthCookie(res, token);
    const csrf = generateCsrfToken();
    setCsrfCookie(res, csrf);
    res.status(201).json({ success: true, message: 'Registration successful', user: user.toSafeObject(), csrfToken: csrf });
  } catch (err) {
    next(err);
  }
};

exports.login = async (req, res, next) => {
  try {
    const { email, password } = req.body;
    if (!email || !password) {
      return res.status(400).json({ success: false, message: 'Email and password are required' });
    }
    const user = await User.findOne({ email: email.toLowerCase().trim() }).select('+password');
    if (!user) {
      return res.status(401).json({ success: false, message: 'Invalid credentials' });
    }
    const match = await user.comparePassword(password);
    if (!match) {
      return res.status(401).json({ success: false, message: 'Invalid credentials' });
    }
    const token = signToken(user);
    setAuthCookie(res, token);
    const csrf = generateCsrfToken();
    setCsrfCookie(res, csrf);
    res.json({ success: true, message: 'Login successful', user: user.toSafeObject(), csrfToken: csrf });
  } catch (err) {
    next(err);
  }
};

exports.logout = async (req, res) => {
  res.cookie('token', '', { ...cookieOptions(), maxAge: 0 });
  res.cookie('csrfToken', '', { httpOnly: false, secure: process.env.NODE_ENV === 'production', sameSite: process.env.NODE_ENV === 'production' ? 'none' : 'lax', maxAge: 0, path: '/' });
  res.json({ success: true, message: 'Logged out successfully' });
};

exports.getProfile = async (req, res) => {
  res.json({ success: true, user: req.user.toSafeObject ? req.user.toSafeObject() : req.user });
};

exports.updateProfile = async (req, res, next) => {
  try {
    const { name, email, phone } = req.body;
    const user = await User.findById(req.user._id);
    if (!user) return res.status(404).json({ success: false, message: 'User not found' });

    if (name !== undefined) {
      if (!name || name.trim().length < 2) return res.status(400).json({ success: false, message: 'Name must be at least 2 characters' });
      user.name = name.trim();
    }
    if (email !== undefined) {
      const normalized = email.toLowerCase().trim();
      if (!/^\S+@\S+\.\S+$/.test(normalized)) return res.status(400).json({ success: false, message: 'Invalid email' });
      const existing = await User.findOne({ email: normalized, _id: { $ne: user._id } });
      if (existing) return res.status(409).json({ success: false, message: 'Email already in use' });
      user.email = normalized;
    }
    if (phone !== undefined) {
      if (!/^[0-9+\-\s()]{7,20}$/.test(phone.trim())) return res.status(400).json({ success: false, message: 'Invalid phone number' });
      user.phone = phone.trim();
    }
    await user.save();
    res.json({ success: true, message: 'Profile updated', user: user.toSafeObject() });
  } catch (err) {
    next(err);
  }
};

exports.changePassword = async (req, res, next) => {
  try {
    const { currentPassword, newPassword, confirmPassword } = req.body;
    if (!currentPassword || !newPassword || !confirmPassword) {
      return res.status(400).json({ success: false, message: 'All password fields are required' });
    }
    if (newPassword !== confirmPassword) {
      return res.status(400).json({ success: false, message: 'New passwords do not match' });
    }
    if (newPassword.length < 6) {
      return res.status(400).json({ success: false, message: 'Password must be at least 6 characters' });
    }
    const user = await User.findById(req.user._id).select('+password');
    const match = await user.comparePassword(currentPassword);
    if (!match) {
      return res.status(401).json({ success: false, message: 'Current password is incorrect' });
    }
    user.password = newPassword;
    await user.save();
    res.json({ success: true, message: 'Password changed successfully' });
  } catch (err) {
    next(err);
  }
};

exports.csrfToken = (req, res) => {
  const token = generateCsrfToken();
  setCsrfCookie(res, token);
  res.json({ success: true, csrfToken: token });
};