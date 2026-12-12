import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from report_engine import add_code_snippet, add_styled_table

def build_back_matter(doc):
    # TEAM CONTRIBUTIONS
    p_tc = doc.add_paragraph()
    p_tc.paragraph_format.space_before = Pt(36)
    p_tc.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_tc = p_tc.add_run("Team Contributions\n")
    r_tc.font.name = "Times New Roman"
    r_tc.font.size = Pt(20)
    r_tc.bold = True
    
    p_desc = doc.add_paragraph()
    p_desc.paragraph_format.space_before = Pt(16)
    p_desc.paragraph_format.line_spacing = 1.3
    p_desc.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_desc.add_run(
        "The Women Safety SOS Alert System was developed collaboratively by all four team members under Group No. 31, "
        "Department of Electronics and Communication Engineering, National Institute of Technology Agartala. "
        "The following allocation identifies each member's primary domain of engineering responsibility. "
        "All members actively participated in project ideation, architectural design, debugging, code reviews, and report compilation:\n\n"
        "1. S.K. Vaseema Anjum (23UEC097) – Full-Stack System Architecture & Emergency Dispatch Engine:\n"
        "Primary responsibility for the core system architecture, coordinating the interaction between React client and Node.js microservices. "
        "Designed and implemented the central SOS actuation pipeline (`sosController.js`), dynamic tokenized tracking session generation, "
        "and integration of the Overpass API for automated law enforcement facility resolution.\n\n"
        "2. Chimbili Taneesha (23UEC098) – Frontend UI/UX Engineering & Real-Time Visualization:\n"
        "Primary responsibility for frontend user interface design, component composition, and responsive styling utilizing React 18, Vite, and Tailwind CSS. "
        "Engineered the safety command dashboard (`Dashboard.jsx`), live tracking map viewer (`Track.jsx`), and incident audit interfaces (`SOSHistory.jsx`), "
        "ensuring minimal cognitive friction during acute panic scenarios.\n\n"
        "3. Krishan Prajapat (23UEC088) – Backend Services, Real-Time WebSockets & Notification Infrastructure:\n"
        "Primary responsibility for server-side service modules, WebSocket pipeline configuration via Socket.IO, and multi-channel notification dispatch. "
        "Implemented Nodemailer SMTP email transport connection pooling (`emailService.js`), cellular SMS dispatch hooks (`smsService.js`), "
        "and delivery outcome audit logging.\n\n"
        "4. Nikhil Sahu (23UEC044) – Database Modeling, Security Engineering & Verification Testing:\n"
        "Primary responsibility for MongoDB NoSQL schema design, Mongoose document modeling (`User`, `EmergencyContact`, `Alert`), "
        "and comprehensive defense-in-depth security hardening. Implemented BCrypt password salting, HttpOnly JWT authentication cookies, "
        "double-submit cookie CSRF verification, express-rate-limit middleware, and coordinated comprehensive functional and security testing."
    ).font.name = "Times New Roman"
    
    doc.add_page_break()
    
    # BIBLIOGRAPHY
    p_bib = doc.add_paragraph()
    p_bib.paragraph_format.space_before = Pt(36)
    p_bib.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_bib = p_bib.add_run("Bibliography\n")
    r_bib.font.name = "Times New Roman"
    r_bib.font.size = Pt(20)
    r_bib.bold = True
    
    bib_entries = [
        "[1] OpenStreetMap Contributors, “Planet dump clone,” Overpass API Documentation and Overpass QL Reference, https://wiki.openstreetmap.org/wiki/Overpass_API, 2026.",
        "[2] Socket.IO Authors, “Socket.IO: Bidirectional and low-latency communication for every platform,” https://socket.io/docs/v4/, 2026.",
        "[3] Express.js Foundation, “Express - Fast, unopinionated, minimalist web framework for Node.js,” https://expressjs.com/, 2026.",
        "[4] MongoDB Inc., “MongoDB Documentation: The Developer Data Platform,” https://www.mongodb.com/docs/, 2026.",
        "[5] Mongoose ODM, “Mongoose: Elegant MongoDB object modeling for Node.js,” https://mongoosejs.com/docs/, 2026.",
        "[6] React Documentation Team, “React: The library for web and native user interfaces,” https://react.dev/, 2026.",
        "[7] Vite Core Team, “Vite: Next Generation Frontend Tooling,” https://vitejs.dev/guide/, 2026.",
        "[8] Tailwind Labs Inc., “Tailwind CSS: A utility-first CSS framework for rapid UI development,” https://tailwindcss.com/docs, 2026.",
        "[9] Nodemailer Project, “Nodemailer: Send e-mails with Node.js,” https://nodemailer.com/about/, 2026.",
        "[10] W3C Geolocation Working Group, “Geolocation API Specification (Second Edition),” World Wide Web Consortium, Recommendation, https://www.w3.org/TR/geolocation-API/, 2026.",
        "[11] R. Fielding and J. Reschke, “Hypertext Transfer Protocol (HTTP/1.1): Authentication,” IETF RFC 7235, 2014.",
        "[12] I. Fette and A. Melnikov, “The WebSocket Protocol,” Internet Engineering Task Force (IETF) RFC 6455, 2011.",
        "[13] M. B. Jones, J. Bradley, and N. Sakimura, “JSON Web Token (JWT),” IETF RFC 7519, 2015.",
        "[14] Open Web Application Security Project (OWASP), “Cross-Site Request Forgery (CSRF) Prevention Cheat Sheet,” OWASP Foundation, 2026.",
        "[15] R. W. Sinnott, “Virtues of the Haversine,” Sky and Telescope, vol. 68, no. 2, p. 159, 1984.",
        "[16] P. Provos and D. Mazieres, “A Future-Adaptable Password Scheme,” in Proceedings of the FREENIX Track: 1999 USENIX Annual Technical Conference, 1999, pp. 81–91.",
        "[17] A. Barth, “HTTP State Management Mechanism (Cookies),” IETF RFC 6265, 2011."
    ]
    
    for entry in bib_entries:
        bp = doc.add_paragraph()
        bp.paragraph_format.line_spacing = 1.25
        bp.paragraph_format.space_after = Pt(6)
        r = bp.add_run(entry)
        r.font.name = "Times New Roman"
        r.font.size = Pt(10.5)
        
    doc.add_page_break()
    
    # APPENDIX A: PROJECT EXECUTION INSTRUCTIONS
    p_ap_a = doc.add_paragraph()
    p_ap_a.paragraph_format.space_before = Pt(36)
    p_ap_a.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_apa = p_ap_a.add_run("CHAPTER A\n\nProject Execution Instructions\n")
    r_apa.font.name = "Times New Roman"
    r_apa.font.size = Pt(20)
    r_apa.bold = True
    
    p_ap_text = doc.add_paragraph()
    p_ap_text.paragraph_format.space_before = Pt(16)
    p_ap_text.paragraph_format.line_spacing = 1.3
    p_ap_text.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_ap_text.add_run(
        "This appendix provides comprehensive, deterministic instructions for configuring, initializing, and operating the "
        "Women Safety SOS Alert System in local development and production environments.\n\n"
        "A.1 System Prerequisites:\n"
        "• Node.js: Version 18.x or Version 22.x LTS installed.\n"
        "• MongoDB: Local MongoDB Community Server running on `mongodb://127.0.0.1:27017` or MongoDB Atlas cloud URI.\n"
        "• Git and Web Browser: Modern evergreen browser (Google Chrome, Mozilla Firefox, or Microsoft Edge).\n\n"
        "A.2 Backend Configuration and Startup:\n"
        "1. Open a terminal and navigate to the backend directory: `cd backend`\n"
        "2. Copy the sample environment file: `cp .env.example .env`\n"
        "3. Configure mandatory environment parameters:\n"
        "   - `PORT=4005`\n"
        "   - `MONGO_URI=mongodb://127.0.0.1:27017/women_safety_sos`\n"
        "   - `JWT_SECRET=super_secret_jwt_key_at_least_16_chars`\n"
        "   - `FRONTEND_URL=http://localhost:5173`\n"
        "   - `SMTP_HOST=smtp.gmail.com`, `SMTP_PORT=587`, `SMTP_USER=user@domain.com`, `SMTP_PASS=app_password`\n"
        "4. Install dependencies: `npm install`\n"
        "5. Launch the backend development server: `npm run dev`\n"
        "   The backend initializes on `http://localhost:4005` and binds the Socket.IO server.\n\n"
        "A.3 Frontend Configuration and Startup:\n"
        "1. Open a second terminal and navigate to the frontend directory: `cd frontend`\n"
        "2. Copy frontend environment file: `cp .env.example .env` (ensure `VITE_API_URL=http://localhost:4005`)\n"
        "3. Install dependencies: `npm install`\n"
        "4. Launch frontend dev server: `npm run dev`\n"
        "   The application is accessible in the browser at `http://localhost:5173`."
    ).font.name = "Times New Roman"
    
    doc.add_page_break()
    
    # APPENDIX B: REST API SPECIFICATION
    p_ap_b = doc.add_paragraph()
    p_ap_b.paragraph_format.space_before = Pt(36)
    p_ap_b.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_apb = p_ap_b.add_run("CHAPTER B\n\nREST API and WebSocket Specification\n")
    r_apb.font.name = "Times New Roman"
    r_apb.font.size = Pt(20)
    r_apb.bold = True
    
    p_apb_text = doc.add_paragraph()
    p_apb_text.paragraph_format.space_before = Pt(16)
    p_apb_text.paragraph_format.line_spacing = 1.3
    p_apb_text.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_apb_text.add_run(
        "This appendix documents the complete RESTful endpoint specification and real-time event signatures exposed by the backend service:"
    ).font.name = "Times New Roman"
    
    headers_api = ["Method", "Endpoint Route", "Auth / Guard", "Payload / Parameters", "Response Specification"]
    data_api = [
        ["POST", "/api/auth/register", "Public", "{ name, email, phone, password }", "HTTP 201; Sets token cookie, returns user"],
        ["POST", "/api/auth/login", "Public", "{ email, password }", "HTTP 200; Sets token cookie, returns user"],
        ["POST", "/api/auth/logout", "Public", "None", "HTTP 200; Clears token and CSRF cookies"],
        ["GET", "/api/auth/me", "protect", "Cookie: token", "HTTP 200; Returns current user profile"],
        ["GET", "/api/auth/csrf", "Public", "None", "HTTP 200; Issues csrf_token cookie and returns token string"],
        ["GET", "/api/contacts", "protect", "Cookie: token", "HTTP 200; Returns array of contacts for user"],
        ["POST", "/api/contacts", "protect + CSRF", "{ name, email, phone, relationship }", "HTTP 201; Returns newly created contact"],
        ["PUT", "/api/contacts/:id", "protect + CSRF", "{ name, email, phone, relationship }", "HTTP 200; Returns updated contact document"],
        ["DELETE", "/api/contacts/:id", "protect + CSRF", "URL parameter :id", "HTTP 200; Deletes contact; confirms removal"],
        ["POST", "/api/sos", "protect + CSRF", "{ latitude, longitude, message }", "HTTP 201; Dispatches emails, returns tracking token"],
        ["GET", "/api/alerts", "protect", "Cookie: token", "HTTP 200; Returns historical alerts list for user"],
        ["GET", "/api/track/:token", "Public", "URL parameter :token", "HTTP 200; Returns public live tracking payload"],
        ["POST", "/api/track/:token/location", "Public", "{ latitude, longitude }", "HTTP 200; Updates last known GPS coordinates"],
        ["POST", "/api/track/:token/stop", "protect", "URL parameter :token", "HTTP 200; Terminates live tracking session"],
        ["GET", "/api/dashboard", "protect", "Cookie: token", "HTTP 200; Returns contact counts, alert stats, recent logs"]
    ]
    add_styled_table(doc, headers_api, data_api, col_widths=[0.8, 1.6, 1.1, 1.6, 1.4], caption="Table B.1: RESTful API Endpoint Specification Matrix")
    
    print("Back matter generated successfully.")
