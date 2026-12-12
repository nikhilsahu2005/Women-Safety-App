import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from report_engine import add_figure, add_callout, add_code_snippet, add_styled_table

def build_chapter_5(doc):
    # CHAPTER 5: FRONTEND ARCHITECTURE, MODULES AND USER EXPERIENCE
    p_ch = doc.add_paragraph()
    p_ch.paragraph_format.space_before = Pt(24)
    p_ch.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_c = p_ch.add_run("CHAPTER 5\n\nFrontend Architecture, Modules and User Experience\n")
    r_c.font.name = "Times New Roman"
    r_c.font.size = Pt(20)
    r_c.bold = True
    
    # 5.1 React Component Hierarchy and State Management Strategy
    p_51 = doc.add_paragraph()
    p_51.paragraph_format.space_before = Pt(16)
    p_51.paragraph_format.space_after = Pt(8)
    r_51 = p_51.add_run("5.1 React Component Hierarchy and State Management Strategy")
    r_51.font.name = "Times New Roman"
    r_51.font.size = Pt(14)
    r_51.bold = True
    
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.add_run(
        "The client application is engineered as a responsive Single Page Application (SPA) utilizing React 18 and Vite. "
        "The frontend architecture is organized into modular layers: atomic UI components (`components/Navbar.jsx`, `components/Sidebar.jsx`), "
        "global state context providers (`context/AuthContext.jsx`), dedicated view controllers (`pages/Dashboard.jsx`, `pages/EmergencyContacts.jsx`, "
        "`pages/SOSHistory.jsx`, `pages/Track.jsx`, `pages/Profile.jsx`), and centralized API client services (`services/api.js`).\n\n"
        "State management follows a hybrid design: global authentication tokens, user profile identity, and CSRF token states are managed "
        "reactively via the `AuthContext` provider using React's Context API. Ephemeral view states (such as active location coordinates, "
        "in-flight SOS actuation spinners, and toast notifications) are maintained via localized React hooks (`useState`, `useEffect`, `useCallback`). "
        "Tailwind CSS utility classes ensure high rendering performance across varied device viewports (smartphones, tablets, and desktop workstations)."
    ).font.name = "Times New Roman"
    
    # 5.2 Landing Interface and Public Information Architecture
    p_52 = doc.add_paragraph()
    p_52.paragraph_format.space_before = Pt(16)
    p_52.paragraph_format.space_after = Pt(8)
    r_52 = p_52.add_run("5.2 Landing Interface and Public Information Architecture")
    r_52.font.name = "Times New Roman"
    r_52.font.size = Pt(14)
    r_52.bold = True
    
    p_land = doc.add_paragraph()
    p_land.paragraph_format.line_spacing = 1.3
    p_land.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_land.add_run(
        "The public landing page (`frontend/src/pages/LandingPage.jsx`) serves as the informative gateway for unauthenticated visitors. "
        "It establishes immediate clarity regarding the platform's emergency mission through a prominent hero banner ('Your Safety, One Tap Away'), "
        "concise 'How It Works' instructional cards, and architectural feature highlights including JWT security, contact rosters, "
        "and real-time live tracking.\n\n"
        "Crucially, the landing page incorporates an unmissable legal and operational disclaimer emphasizing that while the web system facilitates "
        "rapid personal contact notification, it does not replace official national emergency telecommunication services in life-threatening crises."
    ).font.name = "Times New Roman"
    
    # Add Figure 5.1 and 5.2 (Landing Page Screenshots)
    add_figure(doc, "report_assets/fig_landing_hero.png", "Figure 5.1: Women Safety SOS landing page hero section showcasing one-tap assistance and emergency onboarding", width_in=5.4)
    add_figure(doc, "report_assets/fig_landing_features.png", "Figure 5.2: Public portal architectural features overview and institutional emergency service disclaimer", width_in=5.4)
    
    # 5.3 User Onboarding and Security Authentication Interfaces
    p_53 = doc.add_paragraph()
    p_53.paragraph_format.space_before = Pt(16)
    p_53.paragraph_format.space_after = Pt(8)
    r_53 = p_53.add_run("5.3 User Onboarding and Security Authentication Interfaces")
    r_53.font.name = "Times New Roman"
    r_53.font.size = Pt(14)
    r_53.bold = True
    
    p_reg = doc.add_paragraph()
    p_reg.paragraph_format.line_spacing = 1.3
    p_reg.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_reg.add_run(
        "User registration and sign-in interfaces (`Register.jsx` and `Login.jsx`) are designed with ergonomic input fields, client-side regex "
        "validation, and instant error feedback. During registration, the interface validates full name, email formatting, phone number length, "
        "and password matching before dispatching the payload to `/api/auth/register`.\n\n"
        "Upon successful registration or login, the backend issues the HttpOnly authentication cookie, returns sanitized user profile information, "
        "and redirects the client directly to the protected Safety Dashboard."
    ).font.name = "Times New Roman"
    
    # Add Figure 5.3 (Register Screenshot)
    add_figure(doc, "report_assets/fig_register.png", "Figure 5.3: User registration portal featuring client and server-side credential validation and security constraints", width_in=4.6)
    
    # 5.4 Safety Command Center and Instantaneous SOS Action Dashboard
    p_54 = doc.add_paragraph()
    p_54.paragraph_format.space_before = Pt(16)
    p_54.paragraph_format.space_after = Pt(8)
    r_54 = p_54.add_run("5.4 Safety Command Center and Instantaneous SOS Action Dashboard")
    r_54.font.name = "Times New Roman"
    r_54.font.size = Pt(14)
    r_54.bold = True
    
    p_dash = doc.add_paragraph()
    p_dash.paragraph_format.line_spacing = 1.3
    p_dash.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_dash.add_run(
        "The Dashboard (`Dashboard.jsx`) functions as the central emergency nerve center. The user interface prominently surfaces three summary cards: "
        "Total Configured Emergency Contacts, Total Historical SOS Alerts, and Real-Time Location Telemetry Status.\n\n"
        "At the visual core of the viewport resides the primary emergency actuator: an oversized, high-contrast, circular crimson SOS button. "
        "When tapped, the client immediately checks whether trusted emergency contacts are configured. If verified, it requests high-accuracy "
        "spatial coordinates via `navigator.geolocation.getCurrentPosition()`, displays an active dispatch indicator, transmits the emergency payload "
        "to `/api/sos`, and renders instantaneous toast alerts displaying the generated live tracking URL and delivery outcome counters (e.g., '2 accepted, 2 failed')."
    ).font.name = "Times New Roman"
    
    # Add Figure 5.4 and 5.5 (Dashboard Screenshots)
    add_figure(doc, "report_assets/fig_dashboard_initial.png", "Figure 5.4: Initial state safety dashboard displaying emergency contact counts, zero alerts, and standby location status", width_in=5.4)
    add_figure(doc, "report_assets/fig_sos_triggered.png", "Figure 5.5: Active SOS triggered alert interface demonstrating instant tracking link toast, coordinate telemetry, and delivery status", width_in=5.4)
    
    # 5.5 Emergency Contacts Management and Priority Roster
    p_55 = doc.add_paragraph()
    p_55.paragraph_format.space_before = Pt(16)
    p_55.paragraph_format.space_after = Pt(8)
    r_55 = p_55.add_run("5.5 Emergency Contacts Management and Priority Roster")
    r_55.font.name = "Times New Roman"
    r_55.font.size = Pt(14)
    r_55.bold = True
    
    p_con = doc.add_paragraph()
    p_con.paragraph_format.line_spacing = 1.3
    p_con.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_con.add_run(
        "The Emergency Contacts module (`EmergencyContacts.jsx`) provides comprehensive CRUD (Create, Read, Update, Delete) management "
        "for the user's circle of trusted guardians. Users can register multiple contacts, defining their full name, active email address "
        "for automated emergency email broadcasts, phone number for emergency SMS dispatch, and personal relationship descriptor.\n\n"
        "Security checks ensure that each contact mutation is validated for required parameters and bound strictly to the authenticated user ID. "
        "The dashboard dynamically reflects the updated contact count, ensuring users maintain an active safety net before entering high-risk situations."
    ).font.name = "Times New Roman"
    
    # 5.6 Public Tokenized Live Tracking Interface and Map Visualizer
    p_56 = doc.add_paragraph()
    p_56.paragraph_format.space_before = Pt(16)
    p_56.paragraph_format.space_after = Pt(8)
    r_56 = p_56.add_run("5.6 Public Tokenized Live Tracking Interface and Map Visualizer")
    r_56.font.name = "Times New Roman"
    r_56.font.size = Pt(14)
    r_56.bold = True
    
    p_trk = doc.add_paragraph()
    p_trk.paragraph_format.line_spacing = 1.3
    p_trk.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_trk.add_run(
        "The live tracking module (`Track.jsx`) represents the public-facing monitoring interface invoked by guardians upon receiving an emergency alert link "
        "(`http://localhost:5173/track/:token`). The interface operates without authentication, extracting the cryptographic 24-byte hexadecimal token "
        "from the URL parameter (`useParams()`).\n\n"
        "The view queries `/api/track/:token` every 5,000 milliseconds via an active polling interval while concurrently listening for incoming "
        "WebSocket coordinate broadcasts. It renders the distressed user's emergency message, an active session badge ('Live' vs 'Stopped'), "
        "direct Google Maps hyperlinks to the victim's current coordinates, and full details regarding the nearest physical police station "
        "(including station name, address, direct telephone dialer link, and geodesic distance in kilometers)."
    ).font.name = "Times New Roman"
    
    # 5.7 Historical Incident Log and Dispatch Delivery Audit Trail
    p_57 = doc.add_paragraph()
    p_57.paragraph_format.space_before = Pt(16)
    p_57.paragraph_format.space_after = Pt(8)
    r_57 = p_57.add_run("5.7 Historical Incident Log and Dispatch Delivery Audit Trail")
    r_57.font.name = "Times New Roman"
    r_57.font.size = Pt(14)
    r_57.bold = True
    
    p_hist = doc.add_paragraph()
    p_hist.paragraph_format.line_spacing = 1.3
    p_hist.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_hist.add_run(
        "The SOS History page (`SOSHistory.jsx`) maintains an immutable, chronological audit trail of all emergency alerts actuated by the user. "
        "Each alert card details the exact alphanumeric Alert ID, local timestamp, distress message, attached location status, and granular "
        "notification delivery counts (e.g., '2 sent, 2 failed'). Clicking 'View Details' expands the record to reveal individual guardian recipient "
        "delivery statuses, SMTP provider transaction IDs, and associated police station intelligence, providing crucial evidentiary records "
        "for subsequent legal or security investigations."
    ).font.name = "Times New Roman"
    
    # Add Figure 5.6 (SOS History Screenshot)
    add_figure(doc, "report_assets/fig_sos_history.png", "Figure 5.6: Comprehensive SOS history interface detailing past emergency dispatches, timestamps, and notification delivery counters", width_in=5.4)
    
    # 5.8 User Profile and Notification Channel Customization
    p_58 = doc.add_paragraph()
    p_58.paragraph_format.space_before = Pt(16)
    p_58.paragraph_format.space_after = Pt(8)
    r_58 = p_58.add_run("5.8 User Profile and Notification Channel Customization")
    r_58.font.name = "Times New Roman"
    r_58.font.size = Pt(14)
    r_58.bold = True
    
    p_prof = doc.add_paragraph()
    p_prof.paragraph_format.line_spacing = 1.3
    p_prof.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_prof.add_run(
        "The Profile management interface (`Profile.jsx`) permits users to review and update personal identity parameters, including primary telephone "
        "numbers and display names. It allows users to test browser geolocation sensor responsiveness, verify audio alert permissions, and ensure "
        "that their emergency dispatch profile remains current and verified."
    ).font.name = "Times New Roman"
    
    doc.add_page_break()
    print("Chapter 5 generated successfully.")
