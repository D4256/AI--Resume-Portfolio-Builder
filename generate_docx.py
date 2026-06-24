import os
from datetime import datetime
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT

def generate_docx_resume(data):
    doc = Document()

    # =========================
    # PAGE MARGINS (small)
    # =========================
    section = doc.sections[0]
    section.top_margin = Inches(0.4)
    section.bottom_margin = Inches(0.4)
    section.left_margin = Inches(0.5)
    section.right_margin = Inches(0.5)

    # =========================
    # DEFAULT FONT STYLE
    # =========================
    style = doc.styles['Normal']
    style.font.name = 'Arial'
    style.font.size = Pt(10)

    # =========================
    # NAME
    # =========================
    name_para = doc.add_paragraph()
    name_para.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    run = name_para.add_run(data.get("name", "Resume"))
    run.bold = True
    run.font.size = Pt(16)

    # Contact line
    contact = doc.add_paragraph()
    contact.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    contact_run = contact.add_run(
        f"{data.get('email','')} | {data.get('phone','')} | {data.get('linkedin','')} | {data.get('github','')}"
    )
    contact_run.font.size = Pt(9)

    # =========================
    # Helper function for section
    # =========================
    def add_section(title, content):
        if content.strip():
            heading = doc.add_paragraph()
            heading_format = heading.paragraph_format
            heading_format.space_before = Pt(2)
            heading_format.space_after = Pt(2)

            run = heading.add_run(title.upper())
            run.bold = True
            run.font.size = Pt(11)

            para = doc.add_paragraph(content)
            para.paragraph_format.space_after = Pt(2)
            para.paragraph_format.line_spacing = 1
            for r in para.runs:
                r.font.size = Pt(10)

    # =========================
    # Sections
    # =========================
    add_section("Objective", data.get("objective", ""))
    add_section("Education", data.get("education", ""))
    add_section("Skills", data.get("skills", ""))
    add_section("Projects", data.get("projects", ""))
    add_section("Experience", data.get("experience", ""))
    add_section("Achievements", data.get("achievements", ""))

    # =========================
    # SAVE FILE
    # =========================
    output_dir = os.path.join("static", "generated")
    os.makedirs(output_dir, exist_ok=True)

    filename = f"resume_{datetime.now().strftime('%Y%m%d_%H%M%S')}.docx"
    output_path = os.path.join(output_dir, filename)

    doc.save(output_path)
    return output_path