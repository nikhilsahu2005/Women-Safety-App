import os
import sys
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

# Add current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from report_engine import add_field
from report_front_matter import build_front_matter
from report_toc import build_tables_and_figures
from report_ch1 import build_chapter_1
from report_ch2 import build_chapter_2
from report_ch3 import build_chapter_3
from report_ch4 import build_chapter_4
from report_ch5 import build_chapter_5
from report_ch6 import build_chapter_6
from report_ch7 import build_chapter_7
from report_back_matter import build_back_matter
from report_ch_code import inject_in_depth_technical_sections

def main():
    print("Initializing document...")
    doc = docx.Document()
    
    # Configure default section
    section = doc.sections[0]
    section.top_margin = Inches(1.0)
    section.bottom_margin = Inches(1.0)
    section.left_margin = Inches(1.25)
    section.right_margin = Inches(1.25)
    
    # Configure Header & Footer
    footer = section.footer
    f_p = footer.paragraphs[0]
    f_p.alignment = docx.enum.text.WD_ALIGN_PARAGRAPH.CENTER
    add_field(f_p, "PAGE")
    
    header = section.header
    h_p = header.paragraphs[0]
    h_p.alignment = docx.enum.text.WD_ALIGN_PARAGRAPH.RIGHT
    h_run = h_p.add_run("Women Safety SOS Alert System | B.Tech Project Report")
    h_run.font.name = "Times New Roman"
    h_run.font.size = Pt(8.5)
    h_run.font.color.rgb = RGBColor(148, 163, 184)
    
    print("Building Front Matter...")
    build_front_matter(doc)
    
    print("Building Table of Contents & Figure Lists...")
    build_tables_and_figures(doc)
    
    print("Building Chapter 1 (Introduction)...")
    build_chapter_1(doc)
    
    print("Building Chapter 2 (Literature Review)...")
    build_chapter_2(doc)
    
    print("Building Chapter 3 (System Requirements & Design)...")
    build_chapter_3(doc)
    
    print("Building Chapter 4 (Backend Implementation)...")
    build_chapter_4(doc)
    
    print("Building Chapter 5 (Frontend Architecture & Modules)...")
    build_chapter_5(doc)
    
    print("Building Chapter 6 (Testing & Verification)...")
    build_chapter_6(doc)
    
    print("Building Chapter 7 (Conclusion & Future Scope)...")
    build_chapter_7(doc)
    
    print("Building Back Matter (Team Contributions, Bibliography, Appendices)...")
    build_back_matter(doc)
    
    print("Building Chapter C (Production Source Code Archive)...")
    inject_in_depth_technical_sections(doc)
    
    out_path = os.path.abspath("Women_Safety_SOS_Alert_System_Project_Report.docx")
    print(f"Saving compiled report to: {out_path} ...")
    doc.save(out_path)
    file_size_mb = os.path.getsize(out_path) / (1024 * 1024)
    print(f"SUCCESS: Report successfully compiled! File size: {file_size_mb:.2f} MB")

if __name__ == "__main__":
    main()
