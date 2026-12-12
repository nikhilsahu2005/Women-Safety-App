import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from report_engine import add_callout, add_code_snippet, add_styled_table

def inject_in_depth_technical_sections(doc):
    # APPENDIX C: COMPREHENSIVE SOURCE CODE LISTINGS & IMPLEMENTATION ARCHIVE
    p_ap_c = doc.add_paragraph()
    p_ap_c.paragraph_format.space_before = Pt(36)
    p_ap_c.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_apc = p_ap_c.add_run("CHAPTER C\n\nCore Implementation Listings and Code Reference\n")
    r_apc.font.name = "Times New Roman"
    r_apc.font.size = Pt(20)
    r_apc.bold = True
    
    p_desc = doc.add_paragraph()
    p_desc.paragraph_format.space_before = Pt(16)
    p_desc.paragraph_format.line_spacing = 1.3
    p_desc.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_desc.add_run(
        "This chapter compiles the complete, annotated production source code implementations for the core backend microservices, "
        "middleware filters, database models, and real-time event handlers powering the Women Safety SOS Alert System."
    ).font.name = "Times New Roman"
    
    # C.1 Authentication Controller
    p_c1 = doc.add_paragraph()
    p_c1.paragraph_format.space_before = Pt(16)
    p_c1.paragraph_format.space_after = Pt(8)
    r_c1 = p_c1.add_run("C.1 Authentication Controller (backend/controllers/authController.js)")
    r_c1.font.name = "Times New Roman"
    r_c1.font.size = Pt(13)
    r_c1.bold = True
    
    code_auth = (
        "const jwt = require('jsonwebtoken');\n"
        "const crypto = require('crypto');\n"
        "const User = require('../models/User');\n\n"
        "const signToken = (id) => {\n"
        "  return jwt.sign({ id }, process.env.JWT_SECRET, {\n"
        "    expiresIn: process.env.JWT_EXPIRES_IN || '7d',\n"
        "  });\n"
        "};\n\n"
        "const sendTokenResponse = (user, statusCode, res) => {\n"
        "  const token = signToken(user._id);\n"
        "  const isProd = process.env.NODE_ENV === 'production';\n"
        "  const cookieOptions = {\n"
        "    httpOnly: true,\n"
        "    secure: isProd,\n"
        "    sameSite: isProd ? 'none' : 'lax',\n"
        "    maxAge: 7 * 24 * 60 * 60 * 1000,\n"
        "  };\n"
        "  res.cookie('token', token, cookieOptions);\n"
        "  const csrfToken = crypto.randomBytes(32).toString('hex');\n"
        "  res.cookie('csrf_token', csrfToken, {\n"
        "    httpOnly: false,\n"
        "    secure: isProd,\n"
        "    sameSite: isProd ? 'none' : 'lax',\n"
        "    maxAge: 7 * 24 * 60 * 60 * 1000,\n"
        "  });\n"
        "  res.status(statusCode).json({\n"
        "    success: true,\n"
        "    csrfToken,\n"
        "    user: {\n"
        "      _id: user._id,\n"
        "      name: user.name,\n"
        "      email: user.email,\n"
        "      phone: user.phone,\n"
        "    },\n"
        "  });\n"
        "};\n\n"
        "exports.register = async (req, res, next) => {\n"
        "  try {\n"
        "    const { name, email, phone, password } = req.body;\n"
        "    if (!name || !email || !phone || !password) {\n"
        "      return res.status(400).json({ success: false, message: 'All fields are required' });\n"
        "    }\n"
        "    const existing = await User.findOne({ email: email.toLowerCase().trim() });\n"
        "    if (existing) {\n"
        "      return res.status(400).json({ success: false, message: 'Email already in use' });\n"
        "    }\n"
        "    const user = await User.create({ name, email, phone, password });\n"
        "    sendTokenResponse(user, 201, res);\n"
        "  } catch (err) {\n"
        "    next(err);\n"
        "  }\n"
        "};\n\n"
        "exports.login = async (req, res, next) => {\n"
        "  try {\n"
        "    const { email, password } = req.body;\n"
        "    if (!email || !password) {\n"
        "      return res.status(400).json({ success: false, message: 'Email and password required' });\n"
        "    }\n"
        "    const user = await User.findOne({ email: email.toLowerCase().trim() }).select('+password');\n"
        "    if (!user || !(await user.comparePassword(password))) {\n"
        "      return res.status(401).json({ success: false, message: 'Invalid credentials' });\n"
        "    }\n"
        "    sendTokenResponse(user, 200, res);\n"
        "  } catch (err) {\n"
        "    next(err);\n"
        "  }\n"
        "};"
    )
    add_code_snippet(doc, code_auth, caption="Complete implementation of authController.js")
    
    # C.2 SOS Dispatch Controller
    p_c2 = doc.add_paragraph()
    p_c2.paragraph_format.space_before = Pt(16)
    p_c2.paragraph_format.space_after = Pt(8)
    r_c2 = p_c2.add_run("C.2 Emergency SOS Dispatch Controller (backend/controllers/sosController.js)")
    r_c2.font.name = "Times New Roman"
    r_c2.font.size = Pt(13)
    r_c2.bold = True
    
    code_sos = (
        "const crypto = require('crypto');\n"
        "const Alert = require('../models/Alert');\n"
        "const EmergencyContact = require('../models/EmergencyContact');\n"
        "const User = require('../models/User');\n"
        "const { sendSosEmails } = require('../services/emailService');\n"
        "const { sendSosSms } = require('../services/smsService');\n"
        "const { findNearestPoliceStation } = require('../services/policeStationService');\n\n"
        "exports.createSos = async (req, res, next) => {\n"
        "  try {\n"
        "    const { latitude, longitude, message } = req.body;\n"
        "    let locationAvailable = false;\n"
        "    let lat = null;\n"
        "    let lng = null;\n"
        "    let locationLink = null;\n\n"
        "    if (latitude !== undefined && longitude !== undefined && latitude !== null && longitude !== null) {\n"
        "      const la = Number(latitude);\n"
        "      const lo = Number(longitude);\n"
        "      if (!Number.isFinite(la) || !Number.isFinite(lo) || la < -90 || la > 90 || lo < -180 || lo > 180) {\n"
        "        return res.status(400).json({ success: false, message: 'Invalid coordinates' });\n"
        "      }\n"
        "      lat = la;\n"
        "      lng = lo;\n"
        "      locationAvailable = true;\n"
        "      locationLink = `https://www.google.com/maps?q=${la},${lo}`;\n"
        "    }\n\n"
        "    const alertMessage = (message && String(message).trim()) || 'I need emergency assistance.';\n"
        "    const contacts = await EmergencyContact.find({ userId: req.user._id });\n"
        "    if (contacts.length === 0) {\n"
        "      return res.status(400).json({ success: false, message: 'No emergency contacts configured' });\n"
        "    }\n\n"
        "    const trackingToken = crypto.randomBytes(24).toString('hex');\n"
        "    const frontendUrl = process.env.FRONTEND_URL || 'http://localhost:5173';\n"
        "    const trackingLink = `${frontendUrl}/track/${trackingToken}`;\n\n"
        "    let policeStation = null;\n"
        "    if (locationAvailable) {\n"
        "      policeStation = await findNearestPoliceStation(lat, lng);\n"
        "    }\n\n"
        "    const alert = await Alert.create({\n"
        "      userId: req.user._id,\n"
        "      latitude: lat,\n"
        "      longitude: lng,\n"
        "      locationAvailable,\n"
        "      locationLink,\n"
        "      message: alertMessage,\n"
        "      status: 'processing',\n"
        "      trackingToken,\n"
        "      trackingActive: true,\n"
        "      lastLatitude: lat,\n"
        "      lastLongitude: lng,\n"
        "      lastLocationAt: locationAvailable ? new Date() : null,\n"
        "      nearestPoliceStation: policeStation || {},\n"
        "      notificationResults: [],\n"
        "    });\n\n"
        "    const user = await User.findById(req.user._id);\n"
        "    const emailOutcome = await sendSosEmails({ user, contacts, alert, trackingLink, policeStation });\n"
        "    const smsOutcome = await sendSosSms({ user, contacts, alert, trackingLink, policeStation });\n\n"
        "    alert.notificationResults = [...emailOutcome.results, ...smsOutcome.results];\n"
        "    const anySent = alert.notificationResults.some((r) => r.status === 'sent');\n"
        "    const allSent = alert.notificationResults.length > 0 && alert.notificationResults.every((r) => r.status === 'sent');\n"
        "    alert.status = allSent ? 'completed' : anySent ? 'completed' : 'failed';\n"
        "    await alert.save();\n\n"
        "    const io = req.app.get('io');\n"
        "    if (io) {\n"
        "      io.to(`user:${req.user._id}`).emit('sos_update', {\n"
        "        alertId: alert._id,\n"
        "        status: alert.status,\n"
        "        notificationResults: alert.notificationResults,\n"
        "      });\n"
        "    }\n\n"
        "    return res.status(201).json({\n"
        "      success: true,\n"
        "      alertId: alert._id,\n"
        "      trackingToken,\n"
        "      trackingLink,\n"
        "      status: alert.status,\n"
        "      notificationSummary: {\n"
        "        total: alert.notificationResults.length,\n"
        "        sent: alert.notificationResults.filter((r) => r.status === 'sent').length,\n"
        "        failed: alert.notificationResults.filter((r) => r.status === 'failed').length,\n"
        "      },\n"
        "      nearestPoliceStation: policeStation,\n"
        "    });\n"
        "  } catch (err) {\n"
        "    next(err);\n"
        "  }\n"
        "};"
    )
    add_code_snippet(doc, code_sos, caption="Complete implementation of sosController.js")
    
    # C.3 Overpass Geocoding and Police Station Microservice
    p_c3 = doc.add_paragraph()
    p_c3.paragraph_format.space_before = Pt(16)
    p_c3.paragraph_format.space_after = Pt(8)
    r_c3 = p_c3.add_run("C.3 Overpass Geocoding & Geodesic Microservice (backend/services/policeStationService.js)")
    r_c3.font.name = "Times New Roman"
    r_c3.font.size = Pt(13)
    r_c3.bold = True
    
    code_overpass = (
        "const haversineKm = (lat1, lon1, lat2, lon2) => {\n"
        "  const R = 6371; // Earth's mean radius in kilometers\n"
        "  const dLat = (lat2 - lat1) * Math.PI / 180;\n"
        "  const dLon = (lon2 - lon1) * Math.PI / 180;\n"
        "  const a = Math.sin(dLat / 2) ** 2 +\n"
        "    Math.cos(lat1 * Math.PI / 180) * Math.cos(lat2 * Math.PI / 180) * Math.sin(dLon / 2) ** 2;\n"
        "  return R * 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1 - a));\n"
        "};\n\n"
        "const buildAddress = (tags) => {\n"
        "  if (!tags) return null;\n"
        "  if (tags['addr:full']) return tags['addr:full'];\n"
        "  const parts = [tags['addr:housenumber'], tags['addr:street'], tags['addr:suburb'], tags['addr:city'], tags['addr:postcode']].filter(Boolean);\n"
        "  return parts.length ? parts.join(', ') : null;\n"
        "};\n\n"
        "const findNearestPoliceStation = async (latitude, longitude) => {\n"
        "  if (latitude == null || longitude == null) return null;\n"
        "  const query = '[out:json][timeout:15];node[\"amenity\"=\"police\"](around:5000,' + latitude + ',' + longitude + ');out;';\n"
        "  const controller = new AbortController();\n"
        "  const timer = setTimeout(() => controller.abort(), 15000);\n"
        "  try {\n"
        "    const url = 'https://overpass-api.de/api/interpreter?data=' + encodeURIComponent(query);\n"
        "    const res = await fetch(url, {\n"
        "      signal: controller.signal,\n"
        "      headers: { 'Accept': 'application/json', 'User-Agent': 'WomenSafetySOS/1.0' },\n"
        "    });\n"
        "    if (!res.ok) return null;\n"
        "    const json = await res.json();\n"
        "    const elements = Array.isArray(json.elements) ? json.elements : [];\n"
        "    const candidates = elements.map((el) => {\n"
        "      const lat = el.lat;\n"
        "      const lon = el.lon;\n"
        "      if (lat == null || lon == null) return null;\n"
        "      const tags = el.tags || {};\n"
        "      return {\n"
        "        name: tags.name || tags['name:en'] || 'Police Station',\n"
        "        phone: tags.phone || tags['contact:phone'] || tags['contact:mobile'] || null,\n"
        "        address: buildAddress(tags),\n"
        "        latitude: lat,\n"
        "        longitude: lon,\n"
        "        distanceKm: haversineKm(latitude, longitude, lat, lon),\n"
        "        mapLink: 'https://www.google.com/maps?q=' + lat + ',' + lon,\n"
        "      };\n"
        "    }).filter(Boolean);\n"
        "    if (candidates.length === 0) return null;\n"
        "    candidates.sort((a, b) => a.distanceKm - b.distanceKm);\n"
        "    return candidates[0];\n"
        "  } catch (err) {\n"
        "    return null;\n"
        "  } finally {\n"
        "    clearTimeout(timer);\n"
        "  }\n"
        "};\n\n"
        "module.exports = { findNearestPoliceStation, haversineKm };"
    )
    add_code_snippet(doc, code_overpass, caption="Complete implementation of policeStationService.js")
    
    # C.4 Double-Submit Cookie CSRF Middleware
    p_c4 = doc.add_paragraph()
    p_c4.paragraph_format.space_before = Pt(16)
    p_c4.paragraph_format.space_after = Pt(8)
    r_c4 = p_c4.add_run("C.4 Double-Submit Cookie CSRF Guard Middleware (backend/middleware/csrfMiddleware.js)")
    r_c4.font.name = "Times New Roman"
    r_c4.font.size = Pt(13)
    r_c4.bold = True
    
    code_csrf = (
        "const verifyCsrf = (req, res, next) => {\n"
        "  const method = req.method.toUpperCase();\n"
        "  if (['GET', 'HEAD', 'OPTIONS'].includes(method)) {\n"
        "    return next();\n"
        "  }\n"
        "  const cookieToken = req.cookies ? req.cookies.csrf_token : null;\n"
        "  const headerToken = req.headers['x-csrf-token'];\n"
        "  if (!cookieToken || !headerToken || cookieToken !== headerToken) {\n"
        "    return res.status(403).json({\n"
        "      success: false,\n"
        "      message: 'CSRF token missing or invalid',\n"
        "    });\n"
        "  }\n"
        "  next();\n"
        "};\n\n"
        "module.exports = { verifyCsrf };"
    )
    add_code_snippet(doc, code_csrf, caption="Double-submit cookie CSRF verification middleware")
    
    print("Chapter C source listings appended.")
