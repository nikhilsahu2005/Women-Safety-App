import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from report_engine import add_figure, add_callout, add_code_snippet, add_styled_table

def build_chapter_7(doc):
    # CHAPTER 7: CONCLUSION, SOCIETAL IMPACT AND FUTURE ENHANCEMENTS
    p_ch = doc.add_paragraph()
    p_ch.paragraph_format.space_before = Pt(24)
    p_ch.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_c = p_ch.add_run("CHAPTER 7\n\nConclusion, Societal Impact and Future Enhancements\n")
    r_c.font.name = "Times New Roman"
    r_c.font.size = Pt(20)
    r_c.bold = True
    
    # 7.1 Project Summary and Achievement of Objectives
    p_71 = doc.add_paragraph()
    p_71.paragraph_format.space_before = Pt(16)
    p_71.paragraph_format.space_after = Pt(8)
    r_71 = p_71.add_run("7.1 Project Summary and Achievement of Objectives")
    r_71.font.name = "Times New Roman"
    r_71.font.size = Pt(14)
    r_71.bold = True
    
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.add_run(
        "The “Women Safety SOS Alert System” successfully conceptualizes, engineers, and verifies a modern, responsive, and robust "
        "emergency assistance web application tailored for personal protection and rapid distress intervention. Built on the MERN stack "
        "(MongoDB, Express.js, React.js, Node.js), the platform dismantles traditional barriers associated with native smartphone apps, "
        "demonstrating that deterministic, sub-second emergency response can be orchestrated universally across any modern web browser.\n\n"
        "All primary research and development objectives formulated at the project outset have been systematically achieved:\n"
        "1. Instantaneous One-Touch Actuation: Implemented an intuitive, high-contrast emergency safety panel that captures high-precision "
        "GPS coordinates and dispatches distress payloads within sub-second thresholds.\n"
        "2. Automated Law Enforcement Asset Discovery: Integrated the OpenStreetMap Overpass API and formulated an in-memory Haversine geodesic "
        "algorithm to dynamically resolve the nearest physical police station within a 5 km perimeter without recurring proprietary API costs.\n"
        "3. Cryptographic Live Tracking Sessions: Engineered an unguessable 24-byte tokenized live tracking architecture, allowing nominated "
        "guardians to follow real-time coordinate streams without undergoing platform registration.\n"
        "4. Defense-in-Depth Security Integrity: Enforced salted BCrypt password encryption, stateless JWTs stored in HttpOnly/SameSite cookies, "
        "double-submit cookie CSRF defenses, express rate limiting, and object-level authorization across all domain records."
    ).font.name = "Times New Roman"
    
    # 7.2 Societal Relevance and Deployment Feasibility
    p_72 = doc.add_paragraph()
    p_72.paragraph_format.space_before = Pt(16)
    p_72.paragraph_format.space_after = Pt(8)
    r_72 = p_72.add_run("7.2 Societal Relevance and Deployment Feasibility")
    r_72.font.name = "Times New Roman"
    r_72.font.size = Pt(14)
    r_72.bold = True
    
    p_soc = doc.add_paragraph()
    p_soc.paragraph_format.line_spacing = 1.3
    p_soc.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_soc.add_run(
        "The societal implications of this engineering work are profound. In metropolitan and academic settings, vulnerable individuals "
        "frequently commute through isolated transit corridors. By offering an unencumbered safety tool that requires zero installation "
        "and works across smartphones, laptops, and shared terminals, the system fosters empowerment, personal autonomy, and peace of mind. "
        "Furthermore, because the architecture is open-source and leverages free geospatial data providers (OpenStreetMap), it represents "
        "a highly cost-effective, scalable solution for universities, residential campuses, and municipal municipalities seeking to establish "
        "localized community safety frameworks."
    ).font.name = "Times New Roman"
    
    # 7.3 System Limitations and Technical Trade-offs
    p_73 = doc.add_paragraph()
    p_73.paragraph_format.space_before = Pt(16)
    p_73.paragraph_format.space_after = Pt(8)
    r_73 = p_73.add_run("7.3 System Limitations and Technical Trade-offs")
    r_73.font.name = "Times New Roman"
    r_73.font.size = Pt(14)
    r_73.bold = True
    
    p_lim = doc.add_paragraph()
    p_lim.paragraph_format.line_spacing = 1.3
    p_lim.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_lim.add_run(
        "In maintaining engineering rigor and academic integrity, several operational constraints and trade-offs are acknowledged:\n"
        "• Network Dependency: System functionality requires an active internet connection (cellular data or Wi-Fi). In complete RF shielding "
        "or dead-zones where packet transmission fails, distress triggers cannot reach remote cloud servers.\n"
        "• Geolocation Permissions: The browser security model mandates user authorization for location harvesting. If a user denies location "
        "permissions, the alert is dispatched without spatial coordinates.\n"
        "• SMS Gateway Provisioning: Cellular SMS delivery requires paid third-party SMS gateway integration (e.g., Twilio, Fast2SMS) which "
        "was operated under sandbox/mock conditions during testing due to carrier licensing costs."
    ).font.name = "Times New Roman"
    
    # 7.4 Future Research Directions and Roadmap
    p_74 = doc.add_paragraph()
    p_74.paragraph_format.space_before = Pt(16)
    p_74.paragraph_format.space_after = Pt(8)
    r_74 = p_74.add_run("7.4 Future Research Directions and Roadmap")
    r_74.font.name = "Times New Roman"
    r_74.font.size = Pt(14)
    r_74.bold = True
    
    p_fut = doc.add_paragraph()
    p_fut.paragraph_format.line_spacing = 1.3
    p_fut.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_fut.add_run(
        "To extend the capabilities of the delivered prototype, the following engineering enhancements are proposed for future development:\n"
        "1. Offline-First PWA & Web Push Notifications: Integrate service worker caching and Background Sync APIs to queue emergency alerts "
        "when offline, dispatching them automatically upon network reconnection.\n"
        "2. Hardware BLE Peripheral Integration: Interface with low-power Bluetooth (BLE) panic buttons or smart jewelry via Web Bluetooth API, "
        "enabling covert physical distress triggering without touching the smartphone screen.\n"
        "3. Edge AI Audio Distress Detection: Incorporate on-device lightweight TensorFlow.js models capable of recognizing verbal screams "
        "or acoustic distress cues ('Help', 'Bachao') directly through the browser microphone.\n"
        "4. Direct Integration with National Dispatch Systems: Collaborate with municipal law enforcement to pipe verified emergency JSON payloads "
        "directly into Computer Aided Dispatch (CAD) consoles of emergency services (112 Emergency Response Support System)."
    ).font.name = "Times New Roman"
    
    doc.add_page_break()
    print("Chapter 7 generated successfully.")
