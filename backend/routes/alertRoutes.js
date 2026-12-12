const express = require('express');
const router = express.Router();
const { protect } = require('../middleware/authMiddleware');
const sosController = require('../controllers/sosController');

router.use(protect);
router.get('/', sosController.getAlerts);
router.get('/:id', sosController.getAlertById);

module.exports = router;