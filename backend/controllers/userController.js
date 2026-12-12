const User = require('../models/User');
const EmergencyContact = require('../models/EmergencyContact');
const Alert = require('../models/Alert');

exports.getDashboard = async (req, res, next) => {
  try {
    const userId = req.user._id;
    const [contactCount, alertCount, recentAlerts] = await Promise.all([
      EmergencyContact.countDocuments({ userId }),
      Alert.countDocuments({ userId }),
      Alert.find({ userId }).sort({ createdAt: -1 }).limit(5),
    ]);
    res.json({
      success: true,
      dashboard: {
        userName: req.user.name,
        contactCount,
        alertCount,
        recentAlerts,
      },
    });
  } catch (err) {
    next(err);
  }
};