const mongoose = require('mongoose');

const notificationResultSchema = new mongoose.Schema(
  {
    recipient: { type: String, required: true },
    channel: { type: String, default: 'email' },
    status: {
      type: String,
      enum: ['pending', 'sent', 'failed'],
      default: 'pending',
    },
    providerMessageId: { type: String, default: null },
    error: { type: String, default: null },
    attemptedAt: { type: Date, default: null },
  },
  { _id: false }
);

const alertSchema = new mongoose.Schema(
  {
    userId: {
      type: mongoose.Schema.Types.ObjectId,
      ref: 'User',
      required: true,
      index: true,
    },
    latitude: { type: Number, default: null },
    longitude: { type: Number, default: null },
    locationAvailable: { type: Boolean, default: false },
    locationLink: { type: String, default: null },
    message: {
      type: String,
      required: true,
      trim: true,
      maxlength: [500, 'Message must be at most 500 characters'],
    },
    status: {
      type: String,
      enum: ['created', 'processing', 'completed', 'failed'],
      default: 'created',
    },
    notificationResults: { type: [notificationResultSchema], default: [] },
    trackingToken: { type: String, default: null, index: true, unique: true, sparse: true },
    trackingActive: { type: Boolean, default: true },
    lastLatitude: { type: Number, default: null },
    lastLongitude: { type: Number, default: null },
    lastLocationAt: { type: Date, default: null },
    nearestPoliceStation: {
      name: { type: String, default: null },
      phone: { type: String, default: null },
      address: { type: String, default: null },
      latitude: { type: Number, default: null },
      longitude: { type: Number, default: null },
      distanceKm: { type: Number, default: null },
      mapLink: { type: String, default: null },
    },
  },
  { timestamps: true }
);

alertSchema.index({ userId: 1, createdAt: -1 });

module.exports = mongoose.model('Alert', alertSchema);