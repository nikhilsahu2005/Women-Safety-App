import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from report_engine import add_figure, add_callout, add_code_snippet, add_styled_table

def build_chapter_1(doc):
    # CHAPTER 1: INTRODUCTION
    p_ch = doc.add_paragraph()
    p_ch.paragraph_format.space_before = Pt(24)
    p_ch.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_c = p_ch.add_run("CHAPTER 1\n\nIntroduction\n")
    r_c.font.name = "Times New Roman"
    r_c.font.size = Pt(20)
    r_c.bold = True
    
    # 1.1 Background and Motivation
    p_11 = doc.add_paragraph()
    p_11.paragraph_format.space_before = Pt(16)
    p_11.paragraph_format.space_after = Pt(8)
    r_11 = p_11.add_run("1.1 Background and Motivation")
    r_11.font.name = "Times New Roman"
    r_11.font.size = Pt(14)
    r_11.bold = True
    
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.add_run(
        "In contemporary society, personal safety and rapid emergency intervention constitute fundamental human prerogatives. "
        "With rapid urbanization, dynamic workforce mobility, educational decentralization, and non-traditional working hours, "
        "vulnerable demographics—most notably women, students, and lone commuters—frequently traverse transit corridors and public "
        "environments fraught with acute safety risks. Empirical sociological data across global metropolitan centers indicates that "
        "perceived vulnerability and actual incidents of harassment, stalking, and violent assault are exacerbated by the temporal gap "
        "between the emergence of a threat and the mobilization of external assistance.\n\n"
        "Over the past decade, the ubiquity of smartphone devices and high-bandwidth wireless telecommunication networks has fostered "
        "a wide spectrum of mobile safety applications. However, an exhaustive analytical examination of the prevailing safety ecosystem "
        "reveals profound structural and technological bottlenecks. First, conventional native smartphone applications impose high entry "
        "friction, requiring prospective users and emergency responders to download multi-megabyte binaries from commercial app stores, "
        "navigate intrusive OS permission manifests, and endure continuous battery-draining background telemetry polling. Second, modern "
        "mobile operating systems (such as Android and iOS) enforce strict background execution throttling, aggressive memory management, "
        "and aggressive task-killer policies that regularly terminate or sleep emergency listener services without user cognizance.\n\n"
        "Consequently, when a critical emergency erupts, victims find themselves paralyzed by complex navigational hierarchies, "
        "unresponsive touch interfaces, or frozen mobile apps. Parallelly, trusted guardians receiving emergency alerts are frequently "
        "hobbled by fragmented communication channels: an alert might be transmitted via a simple text SMS that lacks dynamic geographical "
        "coordinates, or via proprietary closed-loop platforms that mandate that the recipient also possess the identical application installed. "
        "In life-critical scenarios where every millisecond dictates survival, these points of failure represent unacceptable operational hazards."
    ).font.name = "Times New Roman"
    
    p2 = doc.add_paragraph()
    p2.paragraph_format.line_spacing = 1.3
    p2.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p2.add_run(
        "The motivation underlying the “Women Safety SOS Alert System” stems from the urgent necessity to engineer an instantaneous, "
        "zero-friction, browser-accessible, and platform-agnostic emergency dispatch paradigm. Leveraging modern web capabilities—specifically "
        "the MERN stack (MongoDB, Express.js, React.js, Node.js), high-precision W3C Geolocation standards, real-time bi-directional WebSockets, "
        "and open geospatial telemetry engines—the project demonstrates that life-saving emergency workflows can be orchestrated directly from "
        "any modern web browser without native OS friction."
    ).font.name = "Times New Roman"
    
    # 1.2 Problem Statement
    p_12 = doc.add_paragraph()
    p_12.paragraph_format.space_before = Pt(16)
    p_12.paragraph_format.space_after = Pt(8)
    r_12 = p_12.add_run("1.2 Problem Statement and Societal Urgency")
    r_12.font.name = "Times New Roman"
    r_12.font.size = Pt(14)
    r_12.bold = True
    
    p_prob = doc.add_paragraph()
    p_prob.paragraph_format.line_spacing = 1.3
    p_prob.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_prob.add_run(
        "Modern urban distress scenarios require instantaneous panic response, spatial awareness, and coordinated multi-channel escalation. "
        "The fundamental engineering problem investigated in this project can be formulated as follows:\n\n"
        "“How can an emergency response web architecture be designed to provide deterministic, sub-second panic activation, obtain "
        "continuous spatial telemetry without native app installation, dynamically resolve nearest institutional emergency authorities "
        "using open geospatial services, and broadcast unalterable live tracking pipelines to remote guardians across heterogeneous devices "
        "while enforcing rigorous enterprise-grade security and state privacy?”\n\n"
        "Addressing this multifaceted problem requires solving critical technical trade-offs:"
    ).font.name = "Times New Roman"
    
    bullet_pts = [
        ("Latency vs. Reliability: ", "Ensuring that distress actuation instantly commits an immutable emergency incident to persistence layers while executing concurrent asynchronous dispatch across external SMTP and SMS transports without thread starvation."),
        ("Spatial Accuracy vs. Privacy: ", "Capturing high-accuracy GPS telemetry in browser contexts where device GPS availability varies, providing automatic fallback to network triangulation, and generating cryptographically isolated, tokenized tracking URLs that expose location strictly to authorized recipients without leaking full user profile identities."),
        ("Local Service Resolution: ", "Dynamically identifying physical law enforcement assets (police stations) in the victim's immediate geographic perimeter without relying on costly, rate-limited proprietary mapping APIs."),
        ("State Synchronization: ", "Maintaining seamless real-time bi-directional streaming between the victim's mobile browser, the central cloud coordination server, and distributed monitoring guardians via low-overhead WebSocket tunnels.")
    ]
    for b_title, b_desc in bullet_pts:
        bp = doc.add_paragraph(style='List Bullet')
        bp.paragraph_format.line_spacing = 1.25
        bp.paragraph_format.space_after = Pt(4)
        run_bt = bp.add_run(b_title)
        run_bt.bold = True
        run_bt.font.name = "Times New Roman"
        run_bd = bp.add_run(b_desc)
        run_bd.font.name = "Times New Roman"
        
    # 1.3 Research and Project Objectives
    p_13 = doc.add_paragraph()
    p_13.paragraph_format.space_before = Pt(16)
    p_13.paragraph_format.space_after = Pt(8)
    r_13 = p_13.add_run("1.3 Research and Project Objectives")
    r_13.font.name = "Times New Roman"
    r_13.font.size = Pt(14)
    r_13.bold = True
    
    p_obj = doc.add_paragraph()
    p_obj.paragraph_format.line_spacing = 1.3
    p_obj.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_obj.add_run(
        "To systematically address the problem statement, the primary engineering and research objectives established for this system encompass:"
    ).font.name = "Times New Roman"
    
    objs = [
        "Architect a High-Performance MERN Application: Formulate a lightweight, highly responsive Single Page Application (SPA) utilizing React 18, Vite, and Tailwind CSS, coupled with an asynchronous, non-blocking Node.js/Express RESTful backend.",
        "Deterministic One-Touch SOS Dispatch: Implement a central, fail-safe panic trigger mechanism that immediately aggregates high-resolution GPS coordinates, bundles custom distress messages, and dispatches the alert within a sub-second processing window.",
        "Emergency Contact Relationship Management: Develop robust CRUD interfaces permitting authenticated users to configure, prioritize, and manage an emergency circle of trusted guardians with strict database ownership constraints.",
        "Tokenized Public Live Tracking Interface: Engineer a secure, cryptographically unguessable tracking architecture (24-byte random hexadecimal tokenization) enabling guardians to track the victim's live coordinates in real-time through standard web browsers without requiring account registration.",
        "Autonomous Law Enforcement Spatial Discovery: Integrate the OpenStreetMap Overpass API engine and implement an in-memory Haversine geodesic distance algorithm to automatically locate, geocode, and attach the nearest physical police station within a 5 km perimeter to the emergency payload.",
        "Multi-Channel Notification Infrastructure: Implement an asynchronous notification dispatcher leveraging Nodemailer (SMTP) with full delivery status auditing, logging transmission receipts, message identifiers, and fallback error handling.",
        "Bi-Directional Real-Time State Synchronization: Establish secure, authenticated WebSocket pipelines via Socket.IO to stream instantaneous location updates and alert transitions between active emergency clients.",
        "Defense-in-Depth Security Framework: Enforce salted BCrypt password encryption, stateless JWT credentials encapsulated in HttpOnly/SameSite cookies, double-submit cookie CSRF defenses, rate-limiting middleware, and Helmet HTTP header hardening."
    ]
    for idx, obj in enumerate(objs, 1):
        op = doc.add_paragraph()
        op.paragraph_format.line_spacing = 1.25
        op.paragraph_format.space_after = Pt(4)
        ro_num = op.add_run(f"{idx}. ")
        ro_num.bold = True
        ro_num.font.name = "Times New Roman"
        ro_txt = op.add_run(obj)
        ro_txt.font.name = "Times New Roman"
        
    # 1.4 Scope and Operational Boundaries
    p_14 = doc.add_paragraph()
    p_14.paragraph_format.space_before = Pt(16)
    p_14.paragraph_format.space_after = Pt(8)
    r_14 = p_14.add_run("1.4 Scope and Operational Boundaries")
    r_14.font.name = "Times New Roman"
    r_14.font.size = Pt(14)
    r_14.bold = True
    
    p_sc = doc.add_paragraph()
    p_sc.paragraph_format.line_spacing = 1.3
    p_sc.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_sc.add_run(
        "The project encompasses a full-lifecycle software engineering implementation. The functional scope includes user registration, "
        "secure credential verification, emergency contacts roster curation, one-touch SOS triggering, location telemetry harvesting, "
        "automated law enforcement asset resolution, tokenized live tracking generation, historical alert auditing, and interactive dashboard analytics.\n\n"
        "To maintain rigorous academic and operational honesty, the following operational boundaries and constraints are formally delimited:\n"
        "• Operational Prototype Nature: The system is designed and validated as a fully functional, locally hostable and cloud-deployable prototype. "
        "It does not claim to replace national tier-1 emergency telephone dispatch networks (such as 112 in India or 911 in North America).\n"
        "• Transport Dependencies: E-mail dispatch relies upon external SMTP gateway availability. While SMS routing logic and hooks are implemented, "
        "active cellular SMS delivery is contingent upon external carrier gateway API provisioning (e.g., Twilio or Fast2SMS) and adequate gateway credits.\n"
        "• Geolocation Context: In compliance with modern browser security specifications, high-precision W3C Geolocation requires a secure transport context "
        "(HTTPS) in staging and production environments, though localhost execution permits unrestricted developer testing."
    ).font.name = "Times New Roman"
    
    # 1.5 Key Contributions
    p_15 = doc.add_paragraph()
    p_15.paragraph_format.space_before = Pt(16)
    p_15.paragraph_format.space_after = Pt(8)
    r_15 = p_15.add_run("1.5 Key Engineering Contributions")
    r_15.font.name = "Times New Roman"
    r_15.font.size = Pt(14)
    r_15.bold = True
    
    p_con = doc.add_paragraph()
    p_con.paragraph_format.line_spacing = 1.3
    p_con.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_con.add_run(
        "The primary engineering and intellectual contributions realized through this B.Tech capstone project include:\n"
        "1. Formulation of an App-Less Emergency Ecosystem: Demonstrated that high-fidelity emergency dispatching can be successfully achieved "
        "using modern browser standards, eliminating app-store friction and background service termination risks.\n"
        "2. Deterministic Asynchronous Dispatch Architecture: Designed a resilient Node.js dispatch engine that immediately isolates database "
        "record creation from external network I/O, preventing thread stalls while ensuring complete delivery auditability.\n"
        "3. Automated Law Enforcement Proximity Discovery: Developed an autonomous spatial microservice integrating the Overpass API "
        "and custom spherical trigonometry (Haversine formulate) that discovers physical emergency infrastructure without per-query licensing overhead.\n"
        "4. Tokenized Ephemeral Live Tracking: Devised a cryptographic session model allowing unauthenticated guardians to follow dynamic emergency "
        "telemetry with zero information leakage regarding the victim's general profile or historical logs."
    ).font.name = "Times New Roman"
    
    # Project banner figure
    add_figure(doc, "report_assets/project_banner.png", "Figure 1.1: Official project identification and academic banner of Women Safety SOS Alert System (ECE Dept., NIT Agartala)", width_in=5.8)
    
    # 1.6 Organization of the Report
    p_16 = doc.add_paragraph()
    p_16.paragraph_format.space_before = Pt(16)
    p_16.paragraph_format.space_after = Pt(8)
    r_16 = p_16.add_run("1.6 Organization of the Report")
    r_16.font.name = "Times New Roman"
    r_16.font.size = Pt(14)
    r_16.bold = True
    
    p_org = doc.add_paragraph()
    p_org.paragraph_format.line_spacing = 1.3
    p_org.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_org.add_run(
        "This comprehensive project report is structured into seven substantive chapters and supporting appendices:\n\n"
        "• Chapter 2 (Literature Review and Technology Review): Surveys the historical progression of emergency alert systems, critiques existing "
        "commercial and academic safety platforms, details the chosen MERN technology stack, and contextualizes the proposed architecture.\n"
        "• Chapter 3 (System Requirements and Architectural Design): Formulates formal stakeholder personas, functional requirements (FR-01 to FR-16), "
        "non-functional SLA benchmarks, high-level client-server topology, MongoDB entity-relationship schemas, and geodesic mathematical models.\n"
        "• Chapter 4 (Backend Engineering and Security Architecture): Delves into Express server initialization, BCrypt/JWT authentication pipelines, "
        "defense-in-depth security mitigations (CSRF, Helmet, Rate-limiting), the asynchronous notification engine, and Overpass geocoding.\n"
        "• Chapter 5 (Frontend Architecture, Modules and User Experience): Elaborates on React component hierarchy, state synchronization, "
        "the one-touch SOS safety panel, emergency contacts management, tokenized live tracking, and historical audit interfaces.\n"
        "• Chapter 6 (Comprehensive Testing Plan, Verification and Audit Status): Formulates an exhaustive verification matrix comprising 18 end-to-end "
        "test cases, automated verification scripts, penetration audits, and network latency benchmarks under simulated edge conditions.\n"
        "• Chapter 7 (Conclusion, Societal Impact and Future Enhancements): Summarizes project milestones, analyzes societal impact, transparently "
        "documents prototype limitations, and charts a strategic engineering roadmap for future cellular and hardware integrations.\n"
        "• Supplementary Sections: Include detailed Team Contributions, IEEE Bibliography, Appendix A (Local Deployment Guide), and Appendix B (API Specifications)."
    ).font.name = "Times New Roman"
    
    doc.add_page_break()
    print("Chapter 1 generated successfully.")
