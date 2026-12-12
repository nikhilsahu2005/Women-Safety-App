const nodemailer = require('nodemailer');

const isSmtpConfigured = () => {
  return Boolean(process.env.SMTP_HOST && process.env.SMTP_USER && process.env.SMTP_PASS && process.env.EMAIL_FROM);
};

let transporter = null;
const getTransporter = () => {
  if (transporter) return transporter;
  if (!isSmtpConfigured()) return null;
  transporter = nodemailer.createTransport({
    host: process.env.SMTP_HOST,
    port: Number(process.env.SMTP_PORT) || 587,
    secure: process.env.SMTP_SECURE === 'true',
    auth: {
      user: process.env.SMTP_USER,
      pass: process.env.SMTP_PASS,
    },
  });
  return transporter;
};

const buildEmailHtml = ({ userName, message, createdAt, latitude, longitude, locationLink, locationAvailable, trackingLink, policeStation }) => {
  const locBlock = locationAvailable
    ? `<p><strong>Latitude:</strong> ${latitude}<br/><strong>Longitude:</strong> ${longitude}<br/><a href="${locationLink}">Open location in Google Maps</a></p>`
    : `<p><em>Location was not available for this alert.</em></p>`;
  const trackBlock = trackingLink
    ? `<p><strong>Live tracking:</strong> <a href="${trackingLink}">${trackingLink}</a></p>`
    : '';
  const policeBlock = policeStation && policeStation.name
    ? `<div style="background:#fef2f2;padding:10px;border-radius:8px;margin:10px 0;">
        <p style="margin:0;font-weight:bold;color:#dc2626;">Nearest Police Station</p>
        <p style="margin:4px 0;"><strong>${policeStation.name}</strong>${policeStation.distanceKm ? ` (${policeStation.distanceKm.toFixed(2)} km away)` : ''}</p>
        ${policeStation.phone ? `<p style="margin:4px 0;">Phone: <a href="tel:${policeStation.phone}">${policeStation.phone}</a></p>` : ''}
        ${policeStation.address ? `<p style="margin:4px 0;">Address: ${policeStation.address}</p>` : ''}
        ${policeStation.mapLink ? `<p style="margin:4px 0;"><a href="${policeStation.mapLink}">Open police station in Google Maps</a></p>` : ''}
      </div>`
    : '';
  return `
    <div style="font-family: Arial, sans-serif; color:#1f2937;">
      <h2 style="color:#dc2626;">EMERGENCY SOS ALERT</h2>
      <p><strong>${userName}</strong> has triggered an SOS alert and may need immediate assistance.</p>
      <p><strong>Message:</strong> ${message}</p>
      <p><strong>Time:</strong> ${new Date(createdAt).toLocaleString()}</p>
      ${locBlock}
      ${trackBlock}
      ${policeBlock}
      <hr/>
      <p style="font-size:12px;color:#6b7280;">
        This is an automated emergency notification. Please independently verify the situation and contact the appropriate emergency services if necessary.
      </p>
    </div>
  `;
};

const sendSosEmails = async ({ user, contacts, alert, trackingLink, policeStation }) => {
  const transport = getTransporter();
  const results = [];
  if (!transport) {
    // SMTP not configured: mark all as failed
    for (const c of contacts) {
      results.push({
        recipient: c.email,
        channel: 'email',
        status: 'failed',
        providerMessageId: null,
        error: 'SMTP is not configured on the server',
        attemptedAt: new Date(),
      });
    }
    return { configured: false, results };
  }

  const subject = `EMERGENCY SOS ALERT from ${user.name}`;
  const html = buildEmailHtml({
    userName: user.name,
    message: alert.message,
    createdAt: alert.createdAt,
    latitude: alert.latitude,
    longitude: alert.longitude,
    locationLink: alert.locationLink,
    locationAvailable: alert.locationAvailable,
    trackingLink,
    policeStation,
  });

  for (const c of contacts) {
    try {
      const info = await transport.sendMail({
        from: process.env.EMAIL_FROM,
        to: c.email,
        subject,
        html,
      });
      results.push({
        recipient: c.email,
        channel: 'email',
        status: 'sent',
        providerMessageId: info.messageId || null,
        error: null,
        attemptedAt: new Date(),
      });
    } catch (err) {
      results.push({
        recipient: c.email,
        channel: 'email',
        status: 'failed',
        providerMessageId: null,
        error: 'Email provider rejected the message',
        attemptedAt: new Date(),
      });
    }
  }
  return { configured: true, results };
};

module.exports = { sendSosEmails, isSmtpConfigured };