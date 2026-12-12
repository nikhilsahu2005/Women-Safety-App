import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from report_engine import add_figure, add_callout, add_code_snippet, add_styled_table

def build_chapter_3(doc):
    # CHAPTER 3: SYSTEM REQUIREMENTS AND ARCHITECTURAL DESIGN
    p_ch = doc.add_paragraph()
    p_ch.paragraph_format.space_before = Pt(24)
    p_ch.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_c = p_ch.add_run("CHAPTER 3\n\nSystem Requirements and Architectural Design\n")
    r_c.font.name = "Times New Roman"
    r_c.font.size = Pt(20)
    r_c.bold = True
    
    # 3.1 Stakeholders and User Personas
    p_31 = doc.add_paragraph()
    p_31.paragraph_format.space_before = Pt(16)
    p_31.paragraph_format.space_after = Pt(8)
    r_31 = p_31.add_run("3.1 Stakeholders and User Personas")
    r_31.font.name = "Times New Roman"
    r_31.font.size = Pt(14)
    r_31.bold = True
    
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.add_run(
        "A rigorous requirements engineering process begins with establishing clear stakeholder personas and operational roles. "
        "The Women Safety SOS Alert System identifies three primary stakeholder classifications:\n\n"
        "1. Distressed User / Primary Account Holder (Victim): Individual seeking personal security while commuting or inhabiting vulnerable "
        "environments. Operates the system via mobile or desktop browser to maintain trusted emergency contact circles, verify real-time GPS telemetry, "
        "and actuate the one-touch SOS panic trigger during perceived or imminent danger.\n\n"
        "2. Emergency Guardian / Nominated Contact: Relatives, trusted friends, campus security officers, or local authorities nominated by the primary user. "
        "Guardians require zero platform onboarding; they receive instantaneous notification dispatches (via SMTP email and cellular SMS) containing "
        "the victim's identity, timestamped distress message, direct Google Maps coordinates, nearest law enforcement details, and an unguessable "
        "live tracking web hyperlink allowing dynamic real-time monitoring.\n\n"
        "3. System Administrator / Institutional Dispatcher: Platform operators responsible for monitoring system health, verifying database indexes, "
        "overseeing notification delivery throughput, ensuring compliance with data retention policies, and managing API gateway integrations."
    ).font.name = "Times New Roman"
    
    # 3.2 Detailed Functional Requirements
    p_32 = doc.add_paragraph()
    p_32.paragraph_format.space_before = Pt(16)
    p_32.paragraph_format.space_after = Pt(8)
    r_32 = p_32.add_run("3.2 Comprehensive Functional Requirements (FR-01 to FR-16)")
    r_32.font.name = "Times New Roman"
    r_32.font.size = Pt(14)
    r_32.bold = True
    
    p_fr_intro = doc.add_paragraph()
    p_fr_intro.paragraph_format.line_spacing = 1.3
    p_fr_intro.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_fr_intro.add_run(
        "To establish unequivocal development benchmarks, the system functional capabilities are formally codified in Table 3.1:"
    ).font.name = "Times New Roman"
    
    headers_fr = ["Req. ID", "Functional Requirement Name", "Detailed Operational Specification"]
    data_fr = [
        ["FR-01", "User Account Registration", "Permit new users to register with name, email, phone number, and a secure password (min 6 chars). Enforce unique email indexing."],
        ["FR-02", "Secure Authentication & Session Issuance", "Authenticate credentials via BCrypt salted comparison; issue signed JWT embedded into HttpOnly, SameSite secure cookies."],
        ["FR-03", "CSRF Token Generation & Verification", "Issue cryptographic double-submit CSRF cookie on session initialization; enforce header validation on state-modifying POST/PUT/DELETE requests."],
        ["FR-04", "Emergency Contact Configuration (CRUD)", "Allow authenticated users to add, view, update, and remove trusted emergency contacts (name, email, phone, relationship)."],
        ["FR-05", "Contact Ownership Enforcement", "Strictly restrict contact modifications to the owning user via Mongoose document queries filtering by authenticated user ID."],
        ["FR-06", "One-Touch Emergency SOS Trigger", "Provide a prominent, unmissable red SOS actuation button on the safety dashboard capable of sub-second alert creation."],
        ["FR-07", "Browser Geolocation Acquisition", "Invoke W3C navigator.geolocation.getCurrentPosition with high accuracy; extract latitude and longitude; gracefully handle refusal."],
        ["FR-08", "Google Maps Coordinate Synthesis", "Automatically construct standard web-accessible Google Maps URL hyperlink (https://maps.google.com/?q=lat,lng) from harvested coordinates."],
        ["FR-09", "Overpass Police Station Discovery", "Query Overpass API for amenity=police nodes within 5000m perimeter; compute nearest station using Haversine formula."],
        ["FR-10", "Asynchronous Email Alert Dispatch", "Dispatch HTML-formatted emergency notification emails to all registered contacts via Nodemailer SMTP with tracking hyperlinks."],
        ["FR-11", "Notification Delivery Status Auditing", "Record granular delivery outcomes (sent, failed, provider message ID, error message, timestamp) in the alert's subdocument array."],
        ["FR-12", "Tokenized Live Tracking Session Creation", "Generate 24-byte cryptographically secure random hexadecimal token; expose public unauthenticated tracking endpoint."],
        ["FR-13", "Dynamic Location Streaming Updates", "Permit continuous GPS coordinate updates to an active emergency session, updating lastLatitude, lastLongitude, and lastLocationAt."],
        ["FR-14", "Emergency Session Termination", "Allow primary user to mark emergency resolved, setting trackingActive to false and terminating live coordinate streaming."],
        ["FR-15", "Historical Incident Audit Log", "Render paginated log of all past emergency alerts, detailing timestamp, coordinates, delivery counts, and dispatch outcomes."],
        ["FR-16", "Real-Time WebSocket State Synchronization", "Authenticate Socket.IO handshakes via cookie JWT; join user-specific socket rooms; broadcast instantaneous alert state transitions."]
    ]
    add_styled_table(doc, headers_fr, data_fr, col_widths=[1.0, 2.0, 3.5], caption="Table 3.1: Detailed functional requirements specification (FR-01 to FR-16)")
    
    # 3.3 Non-Functional Requirements
    p_33 = doc.add_paragraph()
    p_33.paragraph_format.space_before = Pt(16)
    p_33.paragraph_format.space_after = Pt(8)
    r_33 = p_33.add_run("3.3 Non-Functional System Requirements and SLA Targets")
    r_33.font.name = "Times New Roman"
    r_33.font.size = Pt(14)
    r_33.bold = True
    
    p_nfr = doc.add_paragraph()
    p_nfr.paragraph_format.line_spacing = 1.3
    p_nfr.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_nfr.add_run(
        "In life-critical emergency software, non-functional attributes (performance, reliability, security, and accessibility) "
        "carry equal significance to functional specifications. Table 3.2 details the operational Service Level Agreement (SLA) metrics:"
    ).font.name = "Times New Roman"
    
    headers_nfr = ["Metric Category", "Parameter Specification", "Target SLA Threshold", "Engineering Enforcement Mechanism"]
    data_nfr = [
        ["Latency", "SOS Trigger-to-Database Persistence", "< 300 milliseconds", "Non-blocking Express event loop; indexed MongoDB writes"],
        ["Latency", "SMTP Email Transport Dispatch", "< 3.0 seconds", "Asynchronous non-blocking worker queue via Nodemailer connection pooling"],
        ["Availability", "Platform Uptime & Service Reliability", "99.9% Target Uptime", "Stateless microservice architecture; automated process restart (PM2 / containerization)"],
        ["Security", "Password Storage Resilience", "BCrypt Salt Factor 10", "Adaptive CPU-hard hashing algorithm resisting GPU brute-force attacks"],
        ["Security", "Session Credential Protection", "HttpOnly, SameSite=Lax", "Total cookie isolation preventing JavaScript cross-site exfiltration"],
        ["Rate Limiting", "API Endpoint Brute-Force Defense", "100 req / 15 mins (API)", "Express-rate-limit middleware with IP tracking and 429 response codes"],
        ["Concurrency", "Simultaneous Active Emergency Connections", "> 1,000 WebSocket streams", "Lightweight Socket.IO event multiplexing on Node.js V8 runtime"],
        ["Usability", "Emergency Action Cognitive Load", "Single Click (One-Touch)", "High-contrast Red SOS actuator prominent on primary viewport"]
    ]
    add_styled_table(doc, headers_nfr, data_nfr, col_widths=[1.2, 1.8, 1.5, 2.0], caption="Table 3.2: Non-functional performance and quality benchmarks")
    
    # 3.4 System Architecture
    p_34 = doc.add_paragraph()
    p_34.paragraph_format.space_before = Pt(16)
    p_34.paragraph_format.space_after = Pt(8)
    r_34 = p_34.add_run("3.4 High-Level Multi-Tier Architectural Design")
    r_34.font.name = "Times New Roman"
    r_34.font.size = Pt(14)
    r_34.bold = True
    
    p_arch = doc.add_paragraph()
    p_arch.paragraph_format.line_spacing = 1.3
    p_arch.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_arch.add_run(
        "The architecture is organized into four decoupled tiers ensuring maximum modularity, fault isolation, and horizontal scalability:\n\n"
        "1. Presentation Tier (Client View): Built with React 18, Vite, and Tailwind CSS. Employs React Context API (`AuthContext`) for global state "
        "management, Axios client interceptors for automatic CSRF token inclusion, and Lucide React iconography for intuitive emergency visualization.\n\n"
        "2. Security & Middleware Tier: Sits at the network boundary. Enforces Helmet HTTP security headers, CORS origin whitelisting, Express JSON "
        "payload parsing (with 1MB body bounds), cookie-parser decryption, rate-limiting counters, double-submit CSRF verification, and JWT authentication guards.\n\n"
        "3. Application Services & Business Logic Tier: Node.js/Express service modules coordinating domain workflows. Contains `authController` (identity lifecycle), "
        "`contactController` (guardian roster CRUD), `sosController` (panic dispatch and live tracking), `emailService` (SMTP delivery engine), and "
        "`policeStationService` (Overpass geocoding and Haversine distance computations).\n\n"
        "4. Data Persistence & Real-Time Transport Tier: Encapsulates MongoDB databases managing `User`, `EmergencyContact`, and `Alert` collections, "
        "interfacing alongside the Socket.IO WebSocket engine to broadcast real-time state mutations to authenticated and public subscribers."
    ).font.name = "Times New Roman"
    
    # Mermaid representation described cleanly
    add_callout(doc, 
        "ARCHITECTURE TOPOLOGY: \n"
        "Client (Browser React App) <---> [HTTPS / WSS] <---> Gateway / Reverse Proxy\n"
        "--> [Express Middleware Pipeline: Helmet -> CORS -> CookieParser -> RateLimiter -> CSRF]\n"
        "--> [Controllers: Auth, Contact, SOS, Track, Dashboard]\n"
        "--> [Domain Services: Nodemailer SMTP, Overpass OSM Geocoding, Haversine Engine]\n"
        "--> [Persistence & Streaming: MongoDB NoSQL Engine + Socket.IO Cluster]",
        title="FIGURE 3.1: ARCHITECTURAL TOPOLOGY SCHEMATIC"
    )
    
    # 3.5 Database Design
    p_35 = doc.add_paragraph()
    p_35.paragraph_format.space_before = Pt(16)
    p_35.paragraph_format.space_after = Pt(8)
    r_35 = p_35.add_run("3.5 Database Schema Design and NoSQL Data Models")
    r_35.font.name = "Times New Roman"
    r_35.font.size = Pt(14)
    r_35.bold = True
    
    p_db = doc.add_paragraph()
    p_db.paragraph_format.line_spacing = 1.3
    p_db.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_db.add_run(
        "The system persists state across three primary MongoDB collections: `users`, `emergencycontacts`, and `alerts`. "
        "The schema design utilizes document referencing for primary entities and embedded subdocuments for transient, immutable logs.\n\n"
        "• users Collection: Represents registered individuals. Stores identity attributes, hashed credentials, and contact details. "
        "Password fields are explicitly designated with `{ select: false }` to prevent accidental leakage in query projections.\n\n"
        "• emergencycontacts Collection: Stores the nominated guardian circle associated with each user. Each document maintains a foreign "
        "key reference (`userId`) pointing to the parent user, indexed to accelerate roster retrieval.\n\n"
        "• alerts Collection: Encapsulates the complete state and lifecycle of an emergency event. Contains spatial telemetry, custom panic messages, "
        "ephemeral tracking session tokens, nearest law enforcement metadata, and an array of embedded `notificationResults` subdocuments detailing "
        "per-recipient delivery audit logs."
    ).font.name = "Times New Roman"
    
    # Tables 3.3, 3.4, 3.5
    headers_u = ["Field Name", "BSON Type", "Index / Constraint", "Functional Description"]
    data_u = [
        ["_id", "ObjectId", "Primary Key (Auto)", "Unique internal document identifier"],
        ["name", "String", "Required, Trim, [2-60 chars]", "Full name of the registered user"],
        ["email", "String", "Required, Unique, Lowercase", "Unique email address for login and notifications"],
        ["phone", "String", "Required, Trim, Regex match", "Contact telephone number for SMS dispatch"],
        ["password", "String", "Required, Min 6, select: false", "BCrypt salted password hash (never projected by default)"],
        ["createdAt", "Date", "Timestamps (Auto)", "Account creation timestamp"],
        ["updatedAt", "Date", "Timestamps (Auto)", "Last account modification timestamp"]
    ]
    add_styled_table(doc, headers_u, data_u, col_widths=[1.5, 1.2, 1.8, 2.0], caption="Table 3.3: User collection schema specification and indexing strategy")
    
    headers_c = ["Field Name", "BSON Type", "Index / Constraint", "Functional Description"]
    data_c = [
        ["_id", "ObjectId", "Primary Key (Auto)", "Unique contact document identifier"],
        ["userId", "ObjectId (ref: User)", "Required, Indexed", "Foreign key reference to parent User document"],
        ["name", "String", "Required, Trim, [2-60 chars]", "Name of the trusted emergency guardian"],
        ["email", "String", "Required, Lowercase, Regex", "Guardian email address for automated emergency alerts"],
        ["phone", "String", "Required, Trim, Regex", "Guardian telephone number for emergency SMS dispatch"],
        ["relationship", "String", "Optional, Trim, Max 30", "Relationship descriptor (e.g., parent, friend, campus police)"],
        ["createdAt / updatedAt", "Date", "Timestamps (Auto)", "Audit timestamps tracking contact lifecycle"]
    ]
    add_styled_table(doc, headers_c, data_c, col_widths=[1.5, 1.4, 1.6, 2.0], caption="Table 3.4: EmergencyContact collection schema and validation constraints")
    
    headers_a = ["Field Name", "BSON Type", "Index / Constraint", "Functional Description"]
    data_a = [
        ["_id", "ObjectId", "Primary Key (Auto)", "Unique emergency alert record identifier"],
        ["userId", "ObjectId (ref: User)", "Required, Indexed", "Reference to the distressed user who actuated the SOS"],
        ["latitude / longitude", "Number (Float)", "Nullable, [-90 to 90 / -180 to 180]", "High-precision GPS coordinates captured at panic trigger"],
        ["locationAvailable", "Boolean", "Default: false", "Flag indicating whether browser GPS acquisition succeeded"],
        ["locationLink", "String", "Nullable, URL formatted", "Direct Google Maps URL formatted with captured coordinates"],
        ["message", "String", "Required, Trim, Max 500", "Custom emergency distress message broadcast to guardians"],
        ["status", "String", "Enum: created, processing, completed, failed", "Lifecycle execution state of the emergency alert"],
        ["trackingToken", "String", "Unique, Indexed, Sparse", "Cryptographically random 24-byte hex token for public live map"],
        ["trackingActive", "Boolean", "Default: true", "Flag permitting or disabling continuous location streaming"],
        ["nearestPoliceStation", "Object (Subdocument)", "Nested {name, phone, address, distanceKm, mapLink}", "Dynamically resolved nearest law enforcement facility via Overpass"],
        ["notificationResults", "Array of Objects", "Embedded schema {recipient, channel, status, error, attemptedAt}", "Granular audit log of each guardian notification delivery attempt"]
    ]
    add_styled_table(doc, headers_a, data_a, col_widths=[1.5, 1.4, 1.6, 2.0], caption="Table 3.5: Alert document schema specification and subdocument definition")
    
    # 3.6 Geodesic Proximity Formulations
    p_36 = doc.add_paragraph()
    p_36.paragraph_format.space_before = Pt(16)
    p_36.paragraph_format.space_after = Pt(8)
    r_36 = p_36.add_run("3.6 Geodesic Proximity Formulations (Haversine Distance Formulation)")
    r_36.font.name = "Times New Roman"
    r_36.font.size = Pt(14)
    r_36.bold = True
    
    p_hav = doc.add_paragraph()
    p_hav.paragraph_format.line_spacing = 1.3
    p_hav.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_hav.add_run(
        "A critical innovation in the system is the autonomous calculation of physical proximity to the nearest law enforcement authority. "
        "Because the surface of the Earth is curved, Euclidean distance metrics ($d = \\sqrt{\\Delta x^2 + \\Delta y^2}$) introduce unacceptably "
        "large spherical distortions. The system implements the Haversine Great-Circle Geodesic Formulation, which accounts for the Earth's "
        "mean spherical radius ($R \\approx 6371\\text{ km}$).\n\n"
        "Let $(\\phi_1, \\lambda_1)$ represent the latitude and longitude of the distressed user in radians, and $(\\phi_2, \\lambda_2)$ represent "
        "the coordinates of a candidate police station node returned by the Overpass API. The angular differences are defined as:\n"
        "$$\\Delta \\phi = \\phi_2 - \\phi_1$$\n"
        "$$\\Delta \\lambda = \\lambda_2 - \\lambda_1$$\n\n"
        "The Haversine square of the half-central angle $a$ is computed as:\n"
        "$$a = \\sin^2\\left(\\frac{\\Delta \\phi}{2}\\right) + \\cos(\\phi_1) \\cdot \\cos(\\phi_2) \\cdot \\sin^2\\left(\\frac{\\Delta \\lambda}{2}\\right)$$\n\n"
        "The great-circle angular distance in radians $c$ is determined via the two-argument inverse tangent function:\n"
        "$$c = 2 \\cdot \\text{atan2}\\left(\\sqrt{a}, \\sqrt{1 - a}\\right)$$\n\n"
        "Finally, the geodesic ground distance $d$ in kilometers is derived as:\n"
        "$$d = R \\cdot c = 6371 \\cdot 2 \\cdot \\text{atan2}\\left(\\sqrt{a}, \\sqrt{1 - a}\\right)$$\n\n"
        "The backend sorts all candidate police station nodes within the 5,000-meter bounding radius in ascending order of $d$, selecting candidate $k=0$ "
        "as the nearest operational law enforcement asset."
    ).font.name = "Times New Roman"
    
    # Haversine code snippet
    code_hav = (
        "const haversineKm = (lat1, lon1, lat2, lon2) => {\n"
        "  const R = 6371; // Earth's mean radius in kilometers\n"
        "  const dLat = (lat2 - lat1) * Math.PI / 180;\n"
        "  const dLon = (lon2 - lon1) * Math.PI / 180;\n"
        "  const a = Math.sin(dLat / 2) ** 2 +\n"
        "    Math.cos(lat1 * Math.PI / 180) * Math.cos(lat2 * Math.PI / 180) * Math.sin(dLon / 2) ** 2;\n"
        "  return R * 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1 - a));\n"
        "};"
    )
    add_code_snippet(doc, code_hav, caption="Haversine geodesic distance formulation in policeStationService.js")
    
    # 3.7 Comprehensive Use-Case Modeling
    p_37 = doc.add_paragraph()
    p_37.paragraph_format.space_before = Pt(16)
    p_37.paragraph_format.space_after = Pt(8)
    r_37 = p_37.add_run("3.7 Comprehensive Use-Case Modeling and State Transitions")
    r_37.font.name = "Times New Roman"
    r_37.font.size = Pt(14)
    r_37.bold = True
    
    p_uc = doc.add_paragraph()
    p_uc.paragraph_format.line_spacing = 1.3
    p_uc.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_uc.add_run(
        "The lifecycle of an emergency event transitions across discrete operational states managed by a rigorous Finite State Machine (FSM):\n"
        "1. IDLE / STANDBY: User authenticated; dashboard displays emergency contact count and GPS hardware readiness status.\n"
        "2. ACTUATED: User presses red SOS button; client acquires high-accuracy GPS coordinates and packages payload.\n"
        "3. CREATED / PROCESSING: Express server creates an Alert document in MongoDB with status 'processing'; generates 24-byte trackingToken.\n"
        "4. GEOSPATIAL RESOLUTION: Asynchronous microservice queries Overpass API, computes nearest police station, and updates subdocument.\n"
        "5. MULTI-CHANNEL DISPATCH: Nodemailer pool sends emails; SMS provider called; delivery receipts recorded in notificationResults.\n"
        "6. ACTIVE TRACKING STREAM: Client and guardians connect to `/track/:token`; WebSocket tunnel streams coordinate updates.\n"
        "7. RESOLVED / TERMINATED: User clicks 'End Emergency'; trackingActive set to false; session sealed for historical audit."
    ).font.name = "Times New Roman"
    
    doc.add_page_break()
    print("Chapter 3 generated successfully.")
