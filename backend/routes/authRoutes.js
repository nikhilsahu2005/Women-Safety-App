const express = require('express');
const router = express.Router();
const { protect } = require('../middleware/authMiddleware');
const { authLimiter } = require('../middleware/rateLimitMiddleware');
const { verifyCsrf } = require('../middleware/csrfMiddleware');
const authController = require('../controllers/authController');

router.post('/register', authLimiter, authController.register);
router.post('/login', authLimiter, authController.login);
router.post('/logout', protect, verifyCsrf, authController.logout);
router.get('/profile', protect, authController.getProfile);
router.put('/profile', protect, verifyCsrf, authController.updateProfile);
router.put('/change-password', protect, verifyCsrf, authController.changePassword);
router.get('/csrf', authController.csrfToken);

module.exports = router;