const isSmsConfigured = () => {
  return Boolean(process.env.TWILIO_ACCOUNT_SID && process.env.TWILIO_AUTH_TOKEN && process.env.TWILIO_FROM_NUMBER);
};

let client = null;
const getClient = () => {
  if (client) return client;
  if (!isSmsConfigured()) return null;
  const twilio = require('twilio');
  client = twilio(process.env.TWILIO_ACCOUNT_SID, process.env.TWILIO_AUTH_TOKEN);
  return client;
};

const buildSmsBody = ({ userName, message, locationLink, locationAvailable, trackingLink, policeStation }) => {
  let body = `EMERGENCY SOS: ${userName} needs help. ${message}`;
  if (locationAvailable && locationLink) body += ` Location: ${locationLink}`;
  if (trackingLink) body += ` Live tracking: ${trackingLink}`;
  if (policeStation && policeStation.name) {
    body += ` Nearest police: ${policeStation.name}`;
    if (policeStation.phone) body += ` (${policeStation.phone})`;
    if (policeStation.mapLink) body += ` ${policeStation.mapLink}`;
  }
  body += ` Please verify and contact emergency services if needed.`;
  return body.slice(0, 1500);
};

const sendSosSms = async ({ user, contacts, alert, trackingLink, policeStation }) => {
  const tw = getClient();
  const results = [];
  if (!tw) {
    for (const c of contacts) {
      if (c.phone) {
        results.push({
          recipient: c.phone,
          channel: 'sms',
          status: 'failed',
          providerMessageId: null,
          error: 'SMS (Twilio) is not configured on the server',
          attemptedAt: new Date(),
        });
      }
    }
    return { configured: false, results };
  }

  for (const c of contacts) {
    if (!c.phone) continue;
    try {
      const msg = await tw.messages.create({
        body: buildSmsBody({
          userName: user.name,
          message: alert.message,
          locationLink: alert.locationLink,
          locationAvailable: alert.locationAvailable,
          trackingLink,
          policeStation,
        }),
        from: process.env.TWILIO_FROM_NUMBER,
        to: c.phone,
      });
      results.push({
        recipient: c.phone,
        channel: 'sms',
        status: 'sent',
        providerMessageId: msg.sid || null,
        error: null,
        attemptedAt: new Date(),
      });
    } catch (err) {
      results.push({
        recipient: c.phone,
        channel: 'sms',
        status: 'failed',
        providerMessageId: null,
        error: 'SMS provider rejected the message',
        attemptedAt: new Date(),
      });
    }
  }
  return { configured: true, results };
};

module.exports = { sendSosSms, isSmsConfigured };