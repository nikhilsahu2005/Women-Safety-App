import sys
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls
from report_engine import set_cell_shading, set_cell_margins, add_field

def build_front_matter(doc):
    # Cover / Title Page
    p_top_sp = doc.add_paragraph()
    p_top_sp.paragraph_format.space_before = Pt(36)
    
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_after = Pt(12)
    run_t = p_title.add_run("WOMEN SAFETY SOS ALERT SYSTEM\n")
    run_t.font.name = "Times New Roman"
    run_t.font.size = Pt(24)
    run_t.bold = True
    run_t.font.color.rgb = RGBColor(15, 23, 42)
    
    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(28)
    run_s = p_sub.add_run("A MERN Stack Based Emergency Assistance Web Application\nBroad Area: Women Safety and Emergency Alert System")
    run_s.font.name = "Times New Roman"
    run_s.font.size = Pt(14)
    run_s.font.color.rgb = RGBColor(51, 65, 85)
    
    p_rep = doc.add_paragraph()
    p_rep.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_rep.paragraph_format.space_after = Pt(24)
    r = p_rep.add_run("A Project Report Submitted to\nNational Institute of Technology Agartala\nfor the award of the degree of\n")
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r_deg = p_rep.add_run("Bachelor of Technology\n")
    r_deg.font.name = "Times New Roman"
    r_deg.font.size = Pt(14)
    r_deg.bold = True
    r_in = p_rep.add_run("in\n")
    r_in.font.name = "Times New Roman"
    r_in.font.size = Pt(12)
    r_dept = p_rep.add_run("Electronics and Communication Engineering\n")
    r_dept.font.name = "Times New Roman"
    r_dept.font.size = Pt(13)
    r_dept.bold = True
    
    p_by = doc.add_paragraph()
    p_by.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_by.paragraph_format.space_after = Pt(12)
    r_by = p_by.add_run("by\n")
    r_by.font.name = "Times New Roman"
    r_by.font.size = Pt(12)
    
    # Students Table on Title Page
    tbl_students = doc.add_table(rows=4, cols=2)
    tbl_students.alignment = WD_TABLE_ALIGNMENT.CENTER
    students_data = [
        ("S.K. Vaseema Anjum", "23UEC097"),
        ("Chimbili Taneesha", "23UEC098"),
        ("Krishan Prajapat", "23UEC088"),
        ("Nikhil Sahu", "23UEC044")
    ]
    for idx, (name, enr) in enumerate(students_data):
        c1 = tbl_students.cell(idx, 0)
        c2 = tbl_students.cell(idx, 1)
        c1.text = name
        c2.text = enr
        c1.width = Inches(3.0)
        c2.width = Inches(1.8)
        set_cell_margins(c1, top=40, bottom=40, left=40, right=40)
        set_cell_margins(c2, top=40, bottom=40, left=40, right=40)
        p1 = c1.paragraphs[0]
        p2 = c2.paragraphs[0]
        p1.runs[0].font.name = "Times New Roman"
        p1.runs[0].font.size = Pt(11.5)
        p1.runs[0].bold = True
        p2.runs[0].font.name = "Times New Roman"
        p2.runs[0].font.size = Pt(11.5)
        p2.runs[0].bold = True
        p2.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        
    p_guide_sp = doc.add_paragraph()
    p_guide_sp.paragraph_format.space_before = Pt(24)
    p_guide_sp.paragraph_format.space_after = Pt(20)
    p_guide_sp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rg = p_guide_sp.add_run("Under the Guidance of\n")
    rg.font.name = "Times New Roman"
    rg.font.size = Pt(12)
    rgn = p_guide_sp.add_run("Dr. Atanu Choudhury\n")
    rgn.font.name = "Times New Roman"
    rgn.font.size = Pt(13)
    rgn.bold = True
    rgd = p_guide_sp.add_run("Associate Professor\nDepartment of Electronics and Communication Engineering\nGroup No. 31 | Academic Year 2025–2026")
    rgd.font.name = "Times New Roman"
    rgd.font.size = Pt(11)
    
    p_inst = doc.add_paragraph()
    p_inst.paragraph_format.space_before = Pt(36)
    p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
    ri = p_inst.add_run("DEPARTMENT OF ELECTRONICS AND COMMUNICATION ENGINEERING\nNATIONAL INSTITUTE OF TECHNOLOGY AGARTALA\nNovember 2026")
    ri.font.name = "Times New Roman"
    ri.font.size = Pt(11.5)
    ri.bold = True
    
    doc.add_page_break()
    
    # ---------------- DEDICATION (Page i) ----------------
    p_d_head = doc.add_paragraph()
    p_d_head.paragraph_format.space_before = Pt(72)
    p_d_head.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rd = p_d_head.add_run("Dedication\n")
    rd.font.name = "Times New Roman"
    rd.font.size = Pt(20)
    rd.bold = True
    
    p_d_body = doc.add_paragraph()
    p_d_body.paragraph_format.space_before = Pt(144)
    p_d_body.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rdb = p_d_body.add_run("Dedicated to our parents, faculties, mentors, and every courageous woman\nstriving for a safer and more empowering world.\n\nYour unyielding faith, support, and sacrifice\nhave illuminated every milestone of our engineering journey.")
    rdb.font.name = "Times New Roman"
    rdb.font.size = Pt(12)
    rdb.italic = True
    rdb.font.color.rgb = RGBColor(51, 65, 85)
    
    doc.add_page_break()
    
    # ---------------- APPROVAL (Page ii) ----------------
    p_app_head = doc.add_paragraph()
    p_app_head.paragraph_format.space_before = Pt(48)
    p_app_head.alignment = WD_ALIGN_PARAGRAPH.CENTER
    ra = p_app_head.add_run("Report Approval for B.Tech\n")
    ra.font.name = "Times New Roman"
    ra.font.size = Pt(20)
    ra.bold = True
    
    p_app_text = doc.add_paragraph()
    p_app_text.paragraph_format.space_before = Pt(36)
    p_app_text.paragraph_format.line_spacing = 1.3
    rat = p_app_text.add_run(
        "This project report entitled “Women Safety SOS Alert System: A MERN Stack Based Emergency Assistance Web Application”, "
        "submitted by S.K. Vaseema Anjum (23UEC097), Chimbili Taneesha (23UEC098), Krishan Prajapat (23UEC088), and Nikhil Sahu (23UEC044), "
        "is approved in partial fulfilment of the requirements for the award of the degree of Bachelor of Technology in "
        "Electronics and Communication Engineering at National Institute of Technology Agartala."
    )
    rat.font.name = "Times New Roman"
    rat.font.size = Pt(12)
    
    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_before = Pt(140)
    
    # Signatures table
    tbl_sig = doc.add_table(rows=2, cols=2)
    tbl_sig.alignment = WD_TABLE_ALIGNMENT.CENTER
    c_hod = tbl_sig.cell(0, 0)
    c_sup = tbl_sig.cell(0, 1)
    c_hod.width = Inches(3.2)
    c_sup.width = Inches(3.2)
    
    p_h = c_hod.paragraphs[0]
    p_h.add_run("______________________________\nHead of the Department\nDepartment of Electronics and\nCommunication Engineering\nNational Institute of Technology Agartala\n\nDate: ________________________").font.name = "Times New Roman"
    
    p_s = c_sup.paragraphs[0]
    p_s.add_run("______________________________\nDr. Atanu Choudhury\nProject Supervisor\nAssociate Professor\nDepartment of Electronics and\nCommunication Engineering\n\nDate: ________________________").font.name = "Times New Roman"
    
    doc.add_page_break()
    
    # ---------------- DECLARATION (Page iii) ----------------
    p_dec_head = doc.add_paragraph()
    p_dec_head.paragraph_format.space_before = Pt(48)
    p_dec_head.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rdec = p_dec_head.add_run("Declaration\n")
    rdec.font.name = "Times New Roman"
    rdec.font.size = Pt(20)
    rdec.bold = True
    
    p_dec_text = doc.add_paragraph()
    p_dec_text.paragraph_format.space_before = Pt(36)
    p_dec_text.paragraph_format.line_spacing = 1.3
    r_dect = p_dec_text.add_run(
        "We hereby declare that the project report entitled “Women Safety SOS Alert System: A MERN Stack Based Emergency Assistance Web Application” "
        "is a genuine record of the work carried out by us under the supervision and guidance of Dr. Atanu Choudhury, Associate Professor, "
        "Department of Electronics and Communication Engineering, National Institute of Technology Agartala.\n\n"
        "The report has been prepared and submitted in partial fulfilment of the requirements for the degree of Bachelor of Technology in "
        "Electronics and Communication Engineering. We further declare that this report has not been submitted previously in part or full "
        "to any other university or institute for the award of any degree or diploma. Wherever materials, open-source libraries, or external APIs "
        "have been utilized, appropriate citations and acknowledgements have been duly incorporated."
    )
    r_dect.font.name = "Times New Roman"
    r_dect.font.size = Pt(12)
    
    p_sp2 = doc.add_paragraph()
    p_sp2.paragraph_format.space_before = Pt(72)
    
    tbl_dec = doc.add_table(rows=4, cols=2)
    tbl_dec.alignment = WD_TABLE_ALIGNMENT.RIGHT
    for idx, (name, enr) in enumerate(students_data):
        c1 = tbl_dec.cell(idx, 0)
        c2 = tbl_dec.cell(idx, 1)
        c1.text = name
        c2.text = enr
        c1.width = Inches(2.6)
        c2.width = Inches(1.6)
        p1 = c1.paragraphs[0]
        p2 = c2.paragraphs[0]
        p1.runs[0].font.name = "Times New Roman"
        p1.runs[0].font.size = Pt(11)
        p2.runs[0].font.name = "Times New Roman"
        p2.runs[0].font.size = Pt(11)
        
    doc.add_page_break()
    
    # ---------------- ACKNOWLEDGEMENT (Page iv) ----------------
    p_ack_head = doc.add_paragraph()
    p_ack_head.paragraph_format.space_before = Pt(48)
    p_ack_head.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rack = p_ack_head.add_run("Acknowledgement\n")
    rack.font.name = "Times New Roman"
    rack.font.size = Pt(20)
    rack.bold = True
    
    p_ack_body = doc.add_paragraph()
    p_ack_body.paragraph_format.space_before = Pt(36)
    p_ack_body.paragraph_format.line_spacing = 1.3
    r_ackb = p_ack_body.add_run(
        "We express our deepest sense of gratitude and respect to our project supervisor, Dr. Atanu Choudhury, Associate Professor, "
        "Department of Electronics and Communication Engineering, National Institute of Technology Agartala, for his invaluable guidance, "
        "continuous encouragement, intellectual stimulation, and constructive feedback throughout the conception, design, and implementation of this project.\n\n"
        "We are profoundly indebted to the Head of the Department, Electronics and Communication Engineering, and the esteemed faculty members "
        "of the department for providing us with the necessary computing infrastructure, academic resources, and an encouraging learning atmosphere.\n\n"
        "We extend our sincere thanks to the administration and technical staff of National Institute of Technology Agartala for facilitating "
        "a supportive academic ecosystem that enabled us to pursue applied engineering challenges.\n\n"
        "Our heartfelt thanks go to our family members and peers whose moral support, patience, and encouragement served as our greatest pillars "
        "of strength during intense development phases. Finally, we acknowledge the global open-source community, particularly the maintainers "
        "of Node.js, Express, React, Vite, MongoDB, Socket.IO, Nodemailer, Tailwind CSS, and the OpenStreetMap / Overpass API project, "
        "whose documentation, open standards, and tools made the development of this emergency assistance prototype possible."
    )
    r_ackb.font.name = "Times New Roman"
    r_ackb.font.size = Pt(12)
    
    doc.add_page_break()
    
    # ---------------- ABSTRACT (Page v) ----------------
    p_abs_head = doc.add_paragraph()
    p_abs_head.paragraph_format.space_before = Pt(48)
    p_abs_head.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rabs = p_abs_head.add_run("Abstract\n")
    rabs.font.name = "Times New Roman"
    rabs.font.size = Pt(20)
    rabs.bold = True
    
    p_abs_body = doc.add_paragraph()
    p_abs_body.paragraph_format.space_before = Pt(28)
    p_abs_body.paragraph_format.line_spacing = 1.3
    p_abs_body.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r_ab = p_abs_body.add_run(
        "Personal safety in urban and semi-urban settings represents one of the most critical societal challenges of the modern era. "
        "Despite pervasive smartphone adoption, many emergency response solutions remain severely hampered by cumbersome mobile installation requirements, "
        "OS-level background app suspensions, intrusive hardware dependencies, and complex navigation flows that fail under acute personal distress. "
        "To mitigate these vulnerabilities, this project presents the “Women Safety SOS Alert System”, an instantaneous, browser-accessible, "
        "and resilient emergency assistance platform engineered on the MERN (MongoDB, Express.js, React.js, Node.js) technology stack.\n\n"
        "The system provides an ultra-low latency, one-touch SOS dispatch workflow that requires zero prior app installations on a responder's device. "
        "Upon emergency button actuation, the frontend captures high-precision spatial telemetry via the W3C Geolocation API, generates an immutable "
        "cryptographic emergency tracking session, and communicates in real time over bi-directional WebSockets (Socket.IO) and RESTful API pipelines. "
        "The backend Node.js microservices layer coordinates an asynchronous multi-channel notification dispatcher using Nodemailer (SMTP) "
        "to deliver direct emergency alerts with live Google Maps hyperlinks to trusted emergency guardians. Concurrently, the platform queries "
        "the OpenStreetMap Overpass API engine to dynamically compute, geocode, and attach the nearest law enforcement jurisdictions (Police Stations) "
        "within a 5,000-meter radius using an optimized Haversine geodesic distance formulation.\n\n"
        "Enterprise-grade security controls are embedded at every architectural boundary, featuring salted BCrypt password hashing, state-isolated "
        "JSON Web Tokens (JWT) preserved within secure HttpOnly/SameSite cookies, double-submit cookie CSRF defenses, express-rate-limit brute force "
        "mitigation, and strict Object-Level Authorization ensuring total isolation between user cohorts. Complete persistence of user profiles, "
        "contact hierarchies, and emergency audit trails is maintained in MongoDB NoSQL databases. The delivered prototype demonstrates a responsive, "
        "deterministic, and fault-tolerant architecture capable of orchestrating life-saving situational awareness during acute emergencies."
    )
    r_ab.font.name = "Times New Roman"
    r_ab.font.size = Pt(11.5)
    
    p_kw = doc.add_paragraph()
    p_kw.paragraph_format.space_before = Pt(18)
    rkw_label = p_kw.add_run("Keywords: ")
    rkw_label.font.name = "Times New Roman"
    rkw_label.font.size = Pt(11)
    rkw_label.bold = True
    
    rkw_val = p_kw.add_run("Women Safety, SOS Emergency Dispatch, MERN Stack, React.js, Node.js, WebSockets, Socket.IO, Geolocation API, Overpass API, Haversine Geodesic, SMTP Notification, CSRF Defense.")
    rkw_val.font.name = "Times New Roman"
    rkw_val.font.size = Pt(11)
    rkw_val.italic = True
    
    doc.add_page_break()
    print("Front matter generated successfully.")
