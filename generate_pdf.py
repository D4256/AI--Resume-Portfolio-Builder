import os
from jinja2 import Environment, FileSystemLoader
from xhtml2pdf import pisa


def generate_pdf_resume(data):
    output_dir = os.path.join("static", "generated")
    os.makedirs(output_dir, exist_ok=True)

    output_pdf_path = os.path.join(output_dir, "resume.pdf")

    selected_template = data.get("template", "resume_profession.html")

    # Sirf modern template ke liye PDF-safe template
    if selected_template == "resume_modern.html":
        selected_template = "resume_modern_pdf.html"
    elif selected_template == "resume_classic.html":
        selected_template = "resume_classic.html"
    elif selected_template == "resume_profession.html":
        selected_template = "resume_profession.html"
    else:
        selected_template = "resume_profession.html"

    template_dir = os.path.join(os.getcwd(), "templates")
    env = Environment(loader=FileSystemLoader(template_dir))

    try:
        template = env.get_template(selected_template)
    except Exception:
        template = env.get_template("resume_profession.html")

    rendered_html = template.render(
        data=data,
        ats_score=data.get("ats_score", ""),
        feedback=data.get("feedback", [])
    )

    with open(output_pdf_path, "w+b") as pdf_file:
        pisa_status = pisa.CreatePDF(rendered_html, dest=pdf_file)

    if pisa_status.err:
        raise Exception("Error while generating PDF")

    return output_pdf_path