const EmergencyContact = require('../models/EmergencyContact');

exports.getContacts = async (req, res, next) => {
  try {
    const contacts = await EmergencyContact.find({ userId: req.user._id }).sort({ createdAt: -1 });
    res.json({ success: true, contacts });
  } catch (err) {
    next(err);
  }
};

exports.createContact = async (req, res, next) => {
  try {
    const { name, email, phone, relationship } = req.body;
    if (!name || !email || !phone || !relationship) {
      return res.status(400).json({ success: false, message: 'All fields are required' });
    }
    const contact = await EmergencyContact.create({
      userId: req.user._id,
      name: name.trim(),
      email: email.toLowerCase().trim(),
      phone: phone.trim(),
      relationship: relationship.trim(),
    });
    res.status(201).json({ success: true, message: 'Contact added', contact });
  } catch (err) {
    if (err.code === 11000) {
      return res.status(409).json({ success: false, message: 'A contact with this email already exists' });
    }
    next(err);
  }
};

exports.updateContact = async (req, res, next) => {
  try {
    const { id } = req.params;
    const contact = await EmergencyContact.findOne({ _id: id, userId: req.user._id });
    if (!contact) {
      return res.status(404).json({ success: false, message: 'Contact not found' });
    }
    const { name, email, phone, relationship } = req.body;
    if (name !== undefined) contact.name = name.trim();
    if (email !== undefined) contact.email = email.toLowerCase().trim();
    if (phone !== undefined) contact.phone = phone.trim();
    if (relationship !== undefined) contact.relationship = relationship.trim();
    await contact.save();
    res.json({ success: true, message: 'Contact updated', contact });
  } catch (err) {
    if (err.code === 11000) {
      return res.status(409).json({ success: false, message: 'A contact with this email already exists' });
    }
    next(err);
  }
};

exports.deleteContact = async (req, res, next) => {
  try {
    const { id } = req.params;
    const result = await EmergencyContact.deleteOne({ _id: id, userId: req.user._id });
    if (result.deletedCount === 0) {
      return res.status(404).json({ success: false, message: 'Contact not found' });
    }
    res.json({ success: true, message: 'Contact deleted' });
  } catch (err) {
    next(err);
  }
};