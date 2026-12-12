const express = require('express');
const router = express.Router();
const { protect } = require('../middleware/authMiddleware');
const { sosLimiter } = require('../middleware/rateLimitMiddleware');
const { verifyCsrf } = require('../middleware/csrfMiddleware');
const sosController = require('../controllers/sosController');

router.use(protect);
router.post('/', sosLimiter, verifyCsrf, sosController.createSos);
router.put('/:id/location', verifyCsrf, sosController.updateLocation);
router.put('/:id/stop-tracking', verifyCsrf, sosController.stopTracking);

module.exports = router;