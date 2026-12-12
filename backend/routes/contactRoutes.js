const express = require('express');
const router = express.Router();
const { protect } = require('../middleware/authMiddleware');
const { verifyCsrf } = require('../middleware/csrfMiddleware');
const contactController = require('../controllers/contactController');

router.use(protect);
router.get('/', contactController.getContacts);
router.post('/', verifyCsrf, contactController.createContact);
router.put('/:id', verifyCsrf, contactController.updateContact);
router.delete('/:id', verifyCsrf, contactController.deleteContact);

module.exports = router;