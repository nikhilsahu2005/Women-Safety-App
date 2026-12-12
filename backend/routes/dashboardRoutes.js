const express = require('express');
const router = express.Router();
const { protect } = require('../middleware/authMiddleware');
const userController = require('../controllers/userController');

router.use(protect);
router.get('/', userController.getDashboard);

module.exports = router;