from flask import Flask, render_template, request, send_file
import os

from llm import improve_summary, improve_project_description
from ats import calculate_ats_score, ats_feedback
from generate_pdf import generate_pdf_resume
from generate_docx import generate_docx_resume
from portfolio import generate_portfolio_content

app = Flask(__name__)

# Create output folder if it doesn't exist
os.makedirs("static/generated", exist_ok=True)


# =========================
# HOME PAGE
# =========================
@app.route('/')
def home():
    return render_template('index.html')


# =========================
# FORM PAGE
# =========================
@app.route('/form')
def form():
    selected_template = request.args.get("template", "resume_professional.html")
    return render_template('form.html', selected_template=selected_template)


# =========================
# GENERATE RESUME
# =========================
@app.route('/generate', methods=['POST'])
def generate():
    data = {
        "name": request.form.get("name", ""),
        "email": request.form.get("email", ""),
        "phone": request.form.get("phone", ""),
        "linkedin": request.form.get("linkedin", ""),
        "github": request.form.get("github", ""),
        "objective": request.form.get("objective", ""),
        "education": request.form.get("education", ""),
        "skills": request.form.get("skills", ""),
        "projects": request.form.get("projects", ""),
        "experience": request.form.get("experience", ""),
        "achievements": request.form.get("achievements", "")
    }

    template = request.form.get("template", "resume_professional.html")
    data["template"] = template

    # AI improvements
    data["objective"] = improve_summary(data["objective"], data["skills"])
    data["projects"] = improve_project_description(data["projects"])

    # ATS analysis
    ats_score = calculate_ats_score(data)
    feedback = ats_feedback(data)

    return render_template(template, data=data, ats_score=ats_score, feedback=feedback)


# =========================
# GENERATE PORTFOLIO
# =========================
@app.route('/portfolio', methods=['POST'])
def portfolio_view():
    data = {
        "name": request.form.get("name", ""),
        "email": request.form.get("email", ""),
        "phone": request.form.get("phone", ""),
        "linkedin": request.form.get("linkedin", ""),
        "github": request.form.get("github", ""),
        "objective": request.form.get("objective", ""),
        "education": request.form.get("education", ""),
        "skills": request.form.get("skills", ""),
        "projects": request.form.get("projects", ""),
        "experience": request.form.get("experience", ""),
        "achievements": request.form.get("achievements", "")
    }

    # Optional AI improvement for portfolio too
    data["objective"] = improve_summary(data["objective"], data["skills"])
    data["projects"] = improve_project_description(data["projects"])

    portfolio_data = generate_portfolio_content(data)
    return render_template("portfolio_modern.html", data=portfolio_data)


# =========================
# DOWNLOAD PDF
# =========================
@app.route('/download_pdf', methods=['POST'])
def download_pdf():
    data = request.form.to_dict()
    pdf_path = generate_pdf_resume(data)
    return send_file(pdf_path, as_attachment=True)


# =========================
# DOWNLOAD DOCX
# =========================
@app.route('/download_docx', methods=['POST'])
def download_docx():
    data = request.form.to_dict()
    docx_path = generate_docx_resume(data)
    return send_file(docx_path, as_attachment=True)


# =========================
# RUN APP
# =========================
if __name__ == '__main__':
    app.run(debug=True)