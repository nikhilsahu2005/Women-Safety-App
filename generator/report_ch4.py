import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from report_engine import add_figure, add_callout, add_code_snippet, add_styled_table

def build_chapter_4(doc):
    # CHAPTER 4: BACKEND ENGINEERING AND SECURITY ARCHITECTURE
    p_ch = doc.add_paragraph()
    p_ch.paragraph_format.space_before = Pt(24)
    p_ch.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_c = p_ch.add_run("CHAPTER 4\n\nBackend Engineering and Security Architecture\n")
    r_c.font.name = "Times New Roman"
    r_c.font.size = Pt(20)
    r_c.bold = True
    
    # 4.1 Express Server Initialization and Modular Pipeline
    p_41 = doc.add_paragraph()
    p_41.paragraph_format.space_before = Pt(16)
    p_41.paragraph_format.space_after = Pt(8)
    r_41 = p_41.add_run("4.1 Express Server Initialization and Modular Pipeline")
    r_41.font.name = "Times New Roman"
    r_41.font.size = Pt(14)
    r_41.bold = True
    
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.add_run(
        "The backend server architecture is decoupled into entry-point lifecycle bootstrapping (`server.js`) and middleware/route "
        "configuration (`app.js`). This segregation adheres to best architectural practices, enabling isolated integration testing "
        "of the Express application instance without binding to live TCP network ports.\n\n"
        "Upon process invocation, `server.js` verifies the presence of mandatory environment variables (`MONGO_URI`, `JWT_SECRET`, `FRONTEND_URL`) "
        "and enforces a cryptographic entropy baseline, requiring `JWT_SECRET` to meet a minimum threshold of 16 characters. "
        "The server establishes an asynchronous connection to the MongoDB cluster via `connectDB()` before binding the HTTP server "
        "and Socket.IO instance to the designated port (default: 4005). Global unhandled promise rejection listeners (`process.on('unhandledRejection')`) "
        "ensure deterministic logging and graceful shutdown during critical infrastructure failures."
    ).font.name = "Times New Roman"
    
    # Code snippet server.js
    code_server = (
        "const start = async () => {\n"
        "  await connectDB();\n"
        "  server.listen(PORT, () => {\n"
        "    console.log(`Server running on port ${PORT}`);\n"
        "    console.log(`Frontend origin: ${process.env.FRONTEND_URL}`);\n"
        "  });\n"
        "};"
    )
    add_code_snippet(doc, code_server, caption="Asynchronous server startup sequence in backend/server.js")
    
    # 4.2 Authentication, Session Management and JWT Lifecycle
    p_42 = doc.add_paragraph()
    p_42.paragraph_format.space_before = Pt(16)
    p_42.paragraph_format.space_after = Pt(8)
    r_42 = p_42.add_run("4.2 Authentication, Session Management and JWT Lifecycle")
    r_42.font.name = "Times New Roman"
    r_42.font.size = Pt(14)
    r_42.bold = True
    
    p_auth = doc.add_paragraph()
    p_auth.paragraph_format.line_spacing = 1.3
    p_auth.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_auth.add_run(
        "User identification and session persistence are governed by a stateless JSON Web Token (JWT) architecture reinforced with "
        "strict defense-in-depth security mitigations:\n\n"
        "• Password Salting & Hashing: User passwords undergo automated pre-save encryption via Mongoose middleware hooks using BCrypt.js. "
        "A computational salt factor of 10 rounds is applied, executing $2^{10}$ hashing iterations to protect stored credentials against offline "
        "dictionary and precomputed rainbow table attacks.\n\n"
        "• HttpOnly Cookie Encapsulation: Rather than storing authentication tokens in browser `localStorage` or `sessionStorage`—which are acutely "
        "vulnerable to Cross-Site Scripting (XSS) credential theft—tokens are transmitted within HTTP response headers using `Set-Cookie` directives. "
        "The cookie is configured with `httpOnly: true`, preventing client-side JavaScript access; `sameSite: 'lax'` to defend against Cross-Site Request "
        "Forgery; and conditional `secure: true` in production HTTPS environments.\n\n"
        "• Protected Route Middleware (`protect`): Inbound requests traversing private API routes pass through the `protect` middleware. "
        "The middleware inspects cookies for the `token` parameter, decodes the JWT signature against `JWT_SECRET`, queries MongoDB to ensure "
        "the corresponding user account remains active, and attaches the sanitized user instance to `req.user`."
    ).font.name = "Times New Roman"
    
    # 4.3 Defense-in-Depth Security Protocols
    p_43 = doc.add_paragraph()
    p_43.paragraph_format.space_before = Pt(16)
    p_43.paragraph_format.space_after = Pt(8)
    r_43 = p_43.add_run("4.3 Defense-in-Depth Security Protocols: CSRF, Helmet and Rate Limiting")
    r_43.font.name = "Times New Roman"
    r_43.font.size = Pt(14)
    r_43.bold = True
    
    p_sec = doc.add_paragraph()
    p_sec.paragraph_format.line_spacing = 1.3
    p_sec.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_sec.add_run(
        "Because authentication cookies are transmitted automatically by browsers on cross-origin requests, relying solely on cookies exposes "
        "an application to Cross-Site Request Forgery (CSRF). The backend implements a robust multi-layered security suite:\n\n"
        "• Double-Submit Cookie CSRF Defense: On initial session establishment or CSRF query (`/api/auth/csrf`), the server generates a cryptographically "
        "secure pseudo-random token and places it in an accessible cookie (`csrf_token`). On any subsequent state-mutating request (POST, PUT, DELETE), "
        "the frontend client must extract this value and supply it within a custom HTTP header (`X-CSRF-Token`). The `verifyCsrf` middleware validates "
        "that the header token matches the cookie token before permitting request execution. Because third-party cross-origin scripts cannot access "
        "or forge client-side cookies under Same-Origin Policy (SOP), unauthorized cross-origin requests are instantaneously rejected with HTTP 403.\n\n"
        "• Express Rate Limiting (`express-rate-limit`): To prevent distributed Denial-of-Service (DDoS) and credential brute-force attacks, the application "
        "deploys tiered rate limiting. General API endpoints are constrained to 100 requests per 15-minute window per IP, while authentication endpoints "
        "(`login`, `register`) enforce aggressive thresholds (5 attempts per 15 minutes) with HTTP 429 'Too Many Requests' back-off signals.\n\n"
        "• HTTP Security Headers (`helmet`): The server employs the Helmet suite to set defensive HTTP headers, including `X-Content-Type-Options: nosniff`, "
        "`X-Frame-Options: DENY` (clickjacking defense), `Strict-Transport-Security` (HSTS), and `Cross-Origin-Resource-Policy`."
    ).font.name = "Times New Roman"
    
    # Table 4.1 Security Matrix
    headers_sec = ["Threat Vector", "Vulnerability Mechanism", "Engineered Defense Protocol", "Enforcement Component"]
    data_sec = [
        ["Credential Theft", "XSS exfiltration of localStorage tokens", "HttpOnly, SameSite=Lax Cookie Storage", "backend/controllers/authController.js"],
        ["Cross-Site Request Forgery", "Unauthorized cross-origin POST triggers", "Double-Submit Cookie Pattern (X-CSRF-Token)", "backend/middleware/csrfMiddleware.js"],
        ["Brute-Force & Credential Stuffing", "Automated dictionary attack on /api/auth", "Tiered IP Rate Limiting (5 req / 15 min)", "backend/middleware/rateLimitMiddleware.js"],
        ["Clickjacking & MIME Sniffing", "iFrame framing and malicious content sniffing", "Helmet Security Headers (CSP, Frame-Options)", "backend/app.js (helmet middleware)"],
        ["Unauthorized Data Access", "Modifying foreign user contacts or alerts", "Object-Level Ownership Validation", "backend/controllers/contactController.js"],
        ["Data Tampering / SQL/NoSQL Injection", "Unsanitized query payload operators", "Mongoose strict schema typing & regex validation", "backend/models/User.js, Alert.js"]
    ]
    add_styled_table(doc, headers_sec, data_sec, col_widths=[1.5, 1.6, 1.8, 1.7], caption="Table 4.1: Security defense matrix across presentation, transport, and data layers")
    
    # 4.4 Emergency Dispatch Engine and Concurrent Asynchronous Notification
    p_44 = doc.add_paragraph()
    p_44.paragraph_format.space_before = Pt(16)
    p_44.paragraph_format.space_after = Pt(8)
    r_44 = p_44.add_run("4.4 Emergency Dispatch Engine and Concurrent Asynchronous Notification")
    r_44.font.name = "Times New Roman"
    r_44.font.size = Pt(14)
    r_44.bold = True
    
    p_disp = doc.add_paragraph()
    p_disp.paragraph_format.line_spacing = 1.3
    p_disp.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_disp.add_run(
        "The core dispatch logic in `backend/controllers/sosController.js` coordinates the transition from panic actuation to multi-channel "
        "notification delivery. To achieve sub-second execution, the dispatch workflow is structured into atomic stages:\n\n"
        "1. Coordinate Validation: Latitude and longitude parameters are validated against finite numerical bounds ($-90 \\le \\text{lat} \\le 90$, "
        "$-180 \\le \\text{lng} \\le 180$). If valid, a direct Google Maps hyperlink (`https://maps.google.com/?q=lat,lng`) is constructed.\n\n"
        "2. Emergency Circle Aggregation: The database is queried for all active `EmergencyContact` records belonging to `req.user._id`. "
        "If zero contacts exist, the system rejects the dispatch with HTTP 400 and an explicit actionable error message.\n\n"
        "3. Cryptographic Token Generation: A cryptographically secure 24-byte tracking token is generated using Node.js `crypto.randomBytes(24).toString('hex')`. "
        "This token serves as an unguessable access key for public live tracking (`/track/:token`).\n\n"
        "4. Asynchronous Dispatch Execution: The alert record is committed to MongoDB with initial status `'processing'`. "
        "Concurrently, `sendSosEmails()` and `sendSosSms()` are invoked. Rather than blocking the HTTP event loop, Nodemailer dispatches emails "
        "across all contact recipients in parallel. Each delivery result (sent vs failed, SMTP transaction ID, error message) is recorded "
        "in the embedded `notificationResults` array, and the alert status is finalized to `'completed'` or `'failed'`."
    ).font.name = "Times New Roman"
    
    # 4.5 Overpass Geocoding and Police Station Resolution Microservice
    p_45 = doc.add_paragraph()
    p_45.paragraph_format.space_before = Pt(16)
    p_45.paragraph_format.space_after = Pt(8)
    r_45 = p_45.add_run("4.5 Overpass Geocoding and Police Station Resolution Microservice")
    r_45.font.name = "Times New Roman"
    r_45.font.size = Pt(14)
    r_45.bold = True
    
    p_pol = doc.add_paragraph()
    p_pol.paragraph_format.line_spacing = 1.3
    p_pol.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_pol.add_run(
        "In `backend/services/policeStationService.js`, the platform interacts with the OpenStreetMap Overpass API interpreter. "
        "A specialized Overpass QL query is synthesized targeting police amenity nodes within a 5,000-meter circular bounding area:\n"
        "`[out:json][timeout:15];node[\"amenity\"=\"police\"](around:5000,lat,lon);out;`\n\n"
        "To prevent thread hangs in the event of upstream network latency, the service binds an `AbortController` configured with a strict "
        "15,000-millisecond execution timeout. Candidate nodes returned by the interpreter are parsed to extract official names (`tags.name`), "
        "telephone contacts (`tags.phone` or `contact:phone`), and localized addresses (`addr:street`, `addr:city`, `addr:postcode`). "
        "Each node's geodesic distance is calculated using the Haversine formula, sorted in ascending distance order, and the nearest asset "
        "is attached to the emergency alert document."
    ).font.name = "Times New Roman"
    
    # 4.6 Real-Time Bi-Directional WebSocket Streaming Pipeline
    p_46 = doc.add_paragraph()
    p_46.paragraph_format.space_before = Pt(16)
    p_46.paragraph_format.space_after = Pt(8)
    r_46 = p_46.add_run("4.6 Real-Time Bi-Directional WebSocket Streaming Pipeline")
    r_46.font.name = "Times New Roman"
    r_46.font.size = Pt(14)
    r_46.bold = True
    
    p_soc = doc.add_paragraph()
    p_soc.paragraph_format.line_spacing = 1.3
    p_soc.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_soc.add_run(
        "Socket.IO connection security is maintained through handshake authentication middleware. When a client initiates a WebSocket connection, "
        "the handshake middleware intercepts the HTTP cookie header, extracts the JWT, and verifies its cryptographic signature. "
        "Upon successful verification, the client socket automatically joins an isolated room dedicated to the user (`user:${userId}`). "
        "Whenever an emergency alert is triggered, updated, or resolved, the server emits targeted event frames (`sos_update`, `location_ping`) "
        "strictly to authorized sockets within that room, guaranteeing total channel privacy."
    ).font.name = "Times New Roman"
    
    # 4.7 Data Sanitization, Error Interception and Boundary Validation
    p_47 = doc.add_paragraph()
    p_47.paragraph_format.space_before = Pt(16)
    p_47.paragraph_format.space_after = Pt(8)
    r_47 = p_47.add_run("4.7 Data Sanitization, Error Interception and Boundary Validation")
    r_47.font.name = "Times New Roman"
    r_47.font.size = Pt(14)
    r_47.bold = True
    
    p_err = doc.add_paragraph()
    p_err.paragraph_format.line_spacing = 1.3
    p_err.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_err.add_run(
        "All incoming data payloads undergo dual-stage boundary validation. At the routing tier, JSON payload dimensions are capped at 1 MB "
        "to avert memory buffer overflow attacks. Mongoose schema definitions enforce strict regular expression validation on email and telephone "
        "strings, string length caps (e.g., maximum 500 characters on emergency messages), and automatic whitespace trimming.\n\n"
        "Global error-handling middleware (`backend/middleware/errorMiddleware.js`) intercepts all uncaught runtime exceptions, formats structured "
        "JSON error responses, and strips internal server stack traces in non-development execution environments to prevent inadvertent "
        "architectural reconnaissance by malicious actors."
    ).font.name = "Times New Roman"
    
    # Add MongoDB Compass screenshots in backend chapter
    add_figure(doc, "report_assets/fig_compass_users.png", "Figure 4.3: MongoDB Compass live user authentication collection view showing indexed fields and BCrypt hashed credentials", width_in=5.4)
    add_figure(doc, "report_assets/fig_compass_contacts.png", "Figure 4.4: MongoDB Compass registered emergency contacts schema view showing userId references and indexing", width_in=5.4)
    add_figure(doc, "report_assets/fig_compass_alerts.png", "Figure 4.5: MongoDB Compass active SOS alert document detailing spatial telemetry, tracking token, and nearest police station", width_in=5.4)
    
    doc.add_page_break()
    print("Chapter 4 generated successfully.")
