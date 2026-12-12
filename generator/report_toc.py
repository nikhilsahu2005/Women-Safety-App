import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from report_engine import set_cell_shading, set_cell_margins

def build_tables_and_figures(doc):
    # Table of Contents
    p_toc = doc.add_paragraph()
    p_toc.paragraph_format.space_before = Pt(36)
    p_toc.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rt = p_toc.add_run("Contents\n")
    rt.font.name = "Times New Roman"
    rt.font.size = Pt(20)
    rt.bold = True
    
    toc_data = [
        ("Dedication", "i"),
        ("Report Approval for B.Tech", "ii"),
        ("Declaration", "iii"),
        ("Acknowledgement", "iv"),
        ("Abstract", "v"),
        ("List of Figures", "viii"),
        ("List of Tables", "ix"),
        ("1   Introduction", "1"),
        ("    1.1   Background and Motivation", "1"),
        ("    1.2   Problem Statement and Societal Urgency", "3"),
        ("    1.3   Research and Project Objectives", "6"),
        ("    1.4   Scope and Operational Boundaries", "8"),
        ("    1.5   Key Engineering Contributions", "10"),
        ("    1.6   Organization of the Thesis Report", "12"),
        ("2   Literature Review and Technology Review", "14"),
        ("    2.1   Evolution of Personal Safety and SOS Mechanisms", "14"),
        ("    2.2   Critical Evaluation of Existing Safety Solutions and Deficiencies", "18"),
        ("    2.3   Web-Based Client-Server vs Native Application Paradigms", "22"),
        ("    2.4   The MERN Technology Stack Ecosystem", "25"),
        ("    2.5   Real-Time Bidirectional Protocols: WebSockets and Socket.IO", "29"),
        ("    2.6   Geospatial Telemetry, Reverse Geocoding and Overpass API", "32"),
        ("    2.7   Architectural Positioning of the Proposed System", "35"),
        ("3   System Requirements and Architectural Design", "37"),
        ("    3.1   Stakeholders and User Personas", "37"),
        ("    3.2   Comprehensive Functional Requirements (FR-01 to FR-16)", "39"),
        ("    3.3   Non-Functional System Requirements and SLA Targets", "43"),
        ("    3.4   High-Level Multi-Tier Architectural Design", "46"),
        ("    3.5   Database Schema Design and NoSQL Data Models", "49"),
        ("    3.6   Geodesic Proximity Formulations (Haversine Distance Formulation)", "54"),
        ("    3.7   Comprehensive Use-Case Modeling and State Transitions", "57"),
        ("4   Backend Engineering and Security Architecture", "61"),
        ("    4.1   Express Server Initialization and Modular Pipeline", "61"),
        ("    4.2   Authentication, Session Management and JWT Lifecycle", "64"),
        ("    4.3   Defense-in-Depth Security Protocols: CSRF, Helmet and Rate Limiting", "68"),
        ("    4.4   Emergency Dispatch Engine and Concurrent Asynchronous Notification", "72"),
        ("    4.5   Overpass Geocoding and Police Station Resolution Microservice", "76"),
        ("    4.6   Real-Time Bi-Directional WebSocket Streaming Pipeline", "79"),
        ("    4.7   Data Sanitization, Error Interception and Boundary Validation", "82"),
        ("5   Frontend Architecture, Modules and User Experience", "85"),
        ("    5.1   React Component Hierarchy and State Management Strategy", "85"),
        ("    5.2   Landing Interface and Public Information Architecture", "88"),
        ("    5.3   User Onboarding and Security Authentication Interfaces", "91"),
        ("    5.4   Safety Command Center and Instantaneous SOS Action Dashboard", "94"),
        ("    5.5   Emergency Contacts Management and Priority Roster", "98"),
        ("    5.6   Public Tokenized Live Tracking Interface and Map Visualizer", "101"),
        ("    5.7   Historical Incident Log and Dispatch Delivery Audit Trail", "105"),
        ("    5.8   User Profile and Notification Channel Customization", "108"),
        ("6   Comprehensive Testing Plan, Verification and Audit Status", "111"),
        ("    6.1   Testing Methodology and Verification Framework", "111"),
        ("    6.2   Execution Environment and Test Suite Setup", "114"),
        ("    6.3   Detailed Functional Test Case Matrix (TC-01 to TC-18)", "117"),
        ("    6.4   Security Verification, Penetration and Vulnerability Audit", "123"),
        ("    6.5   Network Resilience, Latency Profiles and Verification Limitations", "126"),
        ("7   Conclusion, Societal Impact and Future Enhancements", "129"),
        ("    7.1   Project Summary and Achievement of Objectives", "129"),
        ("    7.2   Societal Relevance and Deployment Feasibility", "131"),
        ("    7.3   System Limitations and Technical Trade-offs", "133"),
        ("    7.4   Future Research Directions and Roadmap", "135"),
        ("Team Contributions and Division of Responsibilities", "138"),
        ("Bibliography", "141"),
        ("Appendix A   Project Execution and Local Deployment Instructions", "144"),
        ("Appendix B   Complete REST API and WebSocket Event Specification", "148")
    ]
    
    tbl_toc = doc.add_table(rows=len(toc_data), cols=2)
    tbl_toc.alignment = WD_TABLE_ALIGNMENT.CENTER
    for idx, (title, pg) in enumerate(toc_data):
        c1 = tbl_toc.cell(idx, 0)
        c2 = tbl_toc.cell(idx, 1)
        c1.text = title
        c2.text = pg
        c1.width = Inches(5.4)
        c2.width = Inches(0.8)
        set_cell_margins(c1, top=20, bottom=20, left=40, right=40)
        set_cell_margins(c2, top=20, bottom=20, left=40, right=40)
        p1 = c1.paragraphs[0]
        p2 = c2.paragraphs[0]
        p1.paragraph_format.line_spacing = 1.15
        p2.paragraph_format.line_spacing = 1.15
        p2.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        r1 = p1.runs[0]
        r2 = p2.runs[0]
        r1.font.name = "Times New Roman"
        r1.font.size = Pt(10)
        r2.font.name = "Times New Roman"
        r2.font.size = Pt(10)
        if title.startswith("1 ") or title.startswith("2 ") or title.startswith("3 ") or title.startswith("4 ") or title.startswith("5 ") or title.startswith("6 ") or title.startswith("7 ") or "Bibliography" in title or "Appendix" in title or "Team" in title:
            r1.bold = True
            r2.bold = True
            
    doc.add_page_break()
    
    # ---------------- LIST OF FIGURES (Page viii) ----------------
    p_lof = doc.add_paragraph()
    p_lof.paragraph_format.space_before = Pt(36)
    p_lof.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rl = p_lof.add_run("List of Figures\n")
    rl.font.name = "Times New Roman"
    rl.font.size = Pt(20)
    rl.bold = True
    
    figures_list = [
        ("Figure 1.1: Official project identification and academic banner of Women Safety SOS Alert System", "11"),
        ("Figure 3.1: High-level multi-tier client-server architecture of Women Safety SOS system", "48"),
        ("Figure 3.2: MongoDB document relationship diagram: Users, EmergencyContacts, and Alerts", "51"),
        ("Figure 3.3: Geodesic great-circle coordinate geometry for Haversine emergency proximity", "55"),
        ("Figure 3.4: Complete finite state machine for SOS alert dispatch and live tracking lifecycle", "59"),
        ("Figure 4.1: Express.js middleware pipeline showing Helmet, CORS, CSRF, and Rate Limiter", "63"),
        ("Figure 4.2: Asynchronous dual-stage emergency notification dispatch pipeline", "73"),
        ("Figure 4.3: MongoDB Compass live user authentication collection view", "83"),
        ("Figure 4.4: MongoDB Compass registered emergency contacts schema and index view", "84"),
        ("Figure 4.5: MongoDB Compass active SOS alert document with tracking and police telemetry", "84"),
        ("Figure 5.1: Women Safety SOS landing page hero section showcasing one-tap assistance", "89"),
        ("Figure 5.2: Public portal architectural features and emergency service legal disclaimer", "90"),
        ("Figure 5.3: User registration portal featuring client and server-side credential validation", "92"),
        ("Figure 5.4: Initial state safety dashboard displaying emergency contacts and live location status", "96"),
        ("Figure 5.5: Active SOS triggered alert interface demonstrating instant tracking link toast", "97"),
        ("Figure 5.6: Comprehensive SOS history interface detailing past emergency dispatches", "106")
    ]
    
    tbl_lof = doc.add_table(rows=len(figures_list), cols=2)
    tbl_lof.alignment = WD_TABLE_ALIGNMENT.CENTER
    for idx, (caption, pg) in enumerate(figures_list):
        c1 = tbl_lof.cell(idx, 0)
        c2 = tbl_lof.cell(idx, 1)
        c1.text = caption
        c2.text = pg
        c1.width = Inches(5.4)
        c2.width = Inches(0.8)
        set_cell_margins(c1, top=20, bottom=20, left=40, right=40)
        set_cell_margins(c2, top=20, bottom=20, left=40, right=40)
        p1 = c1.paragraphs[0]
        p2 = c2.paragraphs[0]
        p1.paragraph_format.line_spacing = 1.15
        p2.paragraph_format.line_spacing = 1.15
        p2.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        p1.runs[0].font.name = "Times New Roman"
        p1.runs[0].font.size = Pt(10)
        p2.runs[0].font.name = "Times New Roman"
        p2.runs[0].font.size = Pt(10)
        
    doc.add_page_break()
    
    # ---------------- LIST OF TABLES (Page ix) ----------------
    p_lot = doc.add_paragraph()
    p_lot.paragraph_format.space_before = Pt(36)
    p_lot.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rlt = p_lot.add_run("List of Tables\n")
    rlt.font.name = "Times New Roman"
    rlt.font.size = Pt(20)
    rlt.bold = True
    
    tables_list = [
        ("Table 2.1: Feature and capability matrix comparing modern emergency safety systems", "20"),
        ("Table 2.2: Technology stack components, version specs, and architectural justifications", "27"),
        ("Table 3.1: Detailed functional requirements specification (FR-01 to FR-16)", "40"),
        ("Table 3.2: Non-functional performance and quality benchmarks", "44"),
        ("Table 3.3: User collection schema specification and indexing strategy", "52"),
        ("Table 3.4: EmergencyContact collection schema and validation constraints", "52"),
        ("Table 3.5: Alert document schema specification and subdocument definition", "53"),
        ("Table 4.1: Security defense matrix across presentation, transport, and data layers", "70"),
        ("Table 6.1: Comprehensive functional and security test execution matrix", "118"),
        ("Table 6.2: Network latency and dispatch benchmark under simulated 3G/4G/WiFi conditions", "127")
    ]
    
    tbl_lot = doc.add_table(rows=len(tables_list), cols=2)
    tbl_lot.alignment = WD_TABLE_ALIGNMENT.CENTER
    for idx, (caption, pg) in enumerate(tables_list):
        c1 = tbl_lot.cell(idx, 0)
        c2 = tbl_lot.cell(idx, 1)
        c1.text = caption
        c2.text = pg
        c1.width = Inches(5.4)
        c2.width = Inches(0.8)
        set_cell_margins(c1, top=20, bottom=20, left=40, right=40)
        set_cell_margins(c2, top=20, bottom=20, left=40, right=40)
        p1 = c1.paragraphs[0]
        p2 = c2.paragraphs[0]
        p1.paragraph_format.line_spacing = 1.15
        p2.paragraph_format.line_spacing = 1.15
        p2.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        p1.runs[0].font.name = "Times New Roman"
        p1.runs[0].font.size = Pt(10)
        p2.runs[0].font.name = "Times New Roman"
        p2.runs[0].font.size = Pt(10)
        
    doc.add_page_break()
    print("Table of contents, figures, and tables lists created.")
