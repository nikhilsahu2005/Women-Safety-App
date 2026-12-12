const express = require('express');
const router = express.Router();
const sosController = require('../controllers/sosController');

router.get('/:token', sosController.getTracking);

module.exports = router;