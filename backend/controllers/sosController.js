const crypto = require('crypto');
const Alert = require('../models/Alert');
const EmergencyContact = require('../models/EmergencyContact');
const User = require('../models/User');
const { sendSosEmails } = require('../services/emailService');
const { sendSosSms } = require('../services/smsService');
const { findNearestPoliceStation } = require('../services/policeStationService');

exports.createSos = async (req, res, next) => {
  try {
    const { latitude, longitude, message } = req.body;
    let locationAvailable = false;
    let lat = null;
    let lng = null;
    let locationLink = null;

    if (latitude !== undefined && longitude !== undefined && latitude !== null && longitude !== null) {
      const la = Number(latitude);
      const lo = Number(longitude);
      if (!Number.isFinite(la) || !Number.isFinite(lo) || la < -90 || la > 90 || lo < -180 || lo > 180) {
        return res.status(400).json({ success: false, message: 'Invalid coordinates' });
      }
      lat = la;
      lng = lo;
      locationAvailable = true;
      locationLink = `https://www.google.com/maps?q=${la},${lo}`;
    }

    const alertMessage = (message && String(message).trim()) || 'I need emergency assistance.';

    const contacts = await EmergencyContact.find({ userId: req.user._id });
    if (contacts.length === 0) {
      return res.status(400).json({ success: false, message: 'No emergency contacts configured' });
    }

    const trackingToken = crypto.randomBytes(24).toString('hex');
    const frontendUrl = process.env.FRONTEND_URL || 'http://localhost:5173';
    const trackingLink = `${frontendUrl}/track/${trackingToken}`;

    let policeStation = null;
    if (locationAvailable) {
      policeStation = await findNearestPoliceStation(lat, lng);
    }

    const alert = await Alert.create({
      userId: req.user._id,
      latitude: lat,
      longitude: lng,
      locationAvailable,
      locationLink,
      message: alertMessage,
      status: 'processing',
      trackingToken,
      trackingActive: true,
      lastLatitude: lat,
      lastLongitude: lng,
      lastLocationAt: locationAvailable ? new Date() : null,
      nearestPoliceStation: policeStation || {},
      notificationResults: [],
    });

    const user = await User.findById(req.user._id);

    const emailOutcome = await sendSosEmails({ user, contacts, alert, trackingLink, policeStation });
    const smsOutcome = await sendSosSms({ user, contacts, alert, trackingLink, policeStation });

    alert.notificationResults = [...emailOutcome.results, ...smsOutcome.results];
    const anySent = alert.notificationResults.some((r) => r.status === 'sent');
    const allSent = alert.notificationResults.length > 0 && alert.notificationResults.every((r) => r.status === 'sent');
    alert.status = allSent ? 'completed' : anySent ? 'completed' : 'failed';
    await alert.save();

    const io = req.app.get('io');
    if (io) {
      io.to(`user:${req.user._id.toString()}`).emit('sos:created', {
        alertId: alert._id,
        status: alert.status,
        locationAvailable: alert.locationAvailable,
        trackingToken: alert.trackingToken,
      });
    }

    const sentCount = alert.notificationResults.filter((r) => r.status === 'sent').length;
    const failedCount = alert.notificationResults.filter((r) => r.status === 'failed').length;

    let messageResp = 'SOS alert processed';
    if (sentCount === 0) messageResp = 'SOS alert saved, but no notifications were sent';
    else if (failedCount > 0) messageResp = `SOS alert sent (${sentCount} accepted, ${failedCount} failed)`;

    res.status(201).json({
      success: true,
      message: messageResp,
      alert: {
        id: alert._id,
        createdAt: alert.createdAt,
        locationAvailable: alert.locationAvailable,
        locationLink: alert.locationLink,
        latitude: alert.latitude,
        longitude: alert.longitude,
        message: alert.message,
        status: alert.status,
        trackingToken: alert.trackingToken,
        trackingLink,
        policeStation,
        notificationResults: alert.notificationResults,
        sentCount,
        failedCount,
      },
    });
  } catch (err) {
    next(err);
  }
};

exports.getAlerts = async (req, res, next) => {
  try {
    const page = Math.max(1, parseInt(req.query.page) || 1);
    const limit = Math.min(50, parseInt(req.query.limit) || 20);
    const skip = (page - 1) * limit;
    const [alerts, total] = await Promise.all([
      Alert.find({ userId: req.user._id }).sort({ createdAt: -1 }).skip(skip).limit(limit),
      Alert.countDocuments({ userId: req.user._id }),
    ]);
    res.json({ success: true, alerts, page, total, totalPages: Math.ceil(total / limit) });
  } catch (err) {
    next(err);
  }
};

exports.getAlertById = async (req, res, next) => {
  try {
    const alert = await Alert.findOne({ _id: req.params.id, userId: req.user._id });
    if (!alert) return res.status(404).json({ success: false, message: 'Alert not found' });
    res.json({ success: true, alert });
  } catch (err) {
    next(err);
  }
};
exports.updateLocation = async (req, res, next) => {
  try {
    const { id } = req.params;
    const { latitude, longitude } = req.body;
    const la = Number(latitude);
    const lo = Number(longitude);
    if (!Number.isFinite(la) || !Number.isFinite(lo) || la < -90 || la > 90 || lo < -180 || lo > 180) {
      return res.status(400).json({ success: false, message: 'Invalid coordinates' });
    }
    const alert = await Alert.findOne({ _id: id, userId: req.user._id });
    if (!alert) return res.status(404).json({ success: false, message: 'Alert not found' });
    if (!alert.trackingActive) return res.status(400).json({ success: false, message: 'Tracking is not active' });
    alert.lastLatitude = la;
    alert.lastLongitude = lo;
    alert.lastLocationAt = new Date();
    if (!alert.locationAvailable) {
      alert.locationAvailable = true;
      alert.latitude = la;
      alert.longitude = lo;
      alert.locationLink = `https://www.google.com/maps?q=${la},${lo}`;
    }
    await alert.save();

    const io = req.app.get('io');
    if (io) {
      io.to(`track:${alert.trackingToken}`).emit('track:update', {
        latitude: la,
        longitude: lo,
        locationLink: `https://www.google.com/maps?q=${la},${lo}`,
        updatedAt: alert.lastLocationAt,
      });
    }
    res.json({ success: true });
  } catch (err) {
    next(err);
  }
};

exports.getTracking = async (req, res, next) => {
  try {
    const { token } = req.params;
    const alert = await Alert.findOne({ trackingToken: token });
    if (!alert) return res.status(404).json({ success: false, message: 'Tracking session not found' });
    const lat = alert.lastLatitude != null ? alert.lastLatitude : alert.latitude;
    const lng = alert.lastLongitude != null ? alert.lastLongitude : alert.longitude;
    const available = alert.locationAvailable || (lat != null && lng != null);
    res.json({
      success: true,
      tracking: {
        active: alert.trackingActive,
        message: alert.message,
        locationAvailable: available,
        latitude: lat,
        longitude: lng,
        locationLink: (lat != null && lng != null) ? `https://www.google.com/maps?q=${lat},${lng}` : null,
        updatedAt: alert.lastLocationAt || alert.updatedAt,
        policeStation: alert.nearestPoliceStation || null,
      },
    });
  } catch (err) {
    next(err);
  }
};

exports.stopTracking = async (req, res, next) => {
  try {
    const { id } = req.params;
    const alert = await Alert.findOne({ _id: id, userId: req.user._id });
    if (!alert) return res.status(404).json({ success: false, message: 'Alert not found' });
    alert.trackingActive = false;
    await alert.save();
    res.json({ success: true, message: 'Tracking stopped' });
  } catch (err) {
    next(err);
  }
};