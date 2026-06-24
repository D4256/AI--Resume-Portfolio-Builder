import os
import google.generativeai as genai

# =========================
# Gemini API Configuration
# =========================
API_KEY = os.environ.get("GEMINI_API_KEY")

if API_KEY:
    genai.configure(api_key=API_KEY)

MODEL_NAME = "gemini-1.5-flash"


def _get_model():
    """Return Gemini model if API key exists, else None."""
    if not API_KEY:
        return None
    try:
        return genai.GenerativeModel(MODEL_NAME)
    except Exception as e:
        print(f"[LLM Model Error] {e}")
        return None


# =========================
# Improve Professional Summary
# =========================
def improve_summary(objective, skills=""):
    """
    Improve or generate a professional resume summary
    from the user's objective + skills.
    """
    # fallback if no input
    if not objective and not skills:
        return "Motivated Computer Science student with strong interest in software development, problem solving, and building impactful technical solutions."

    model = _get_model()
    if not model:
        # local fallback if API is unavailable
        if objective:
            return objective
        return f"Computer Science student skilled in {skills}, with interest in software development, web technologies, and practical problem solving."

    prompt = f"""
You are an expert resume writer.

Rewrite the following student resume objective into a strong, professional, ATS-friendly summary for a resume.

Rules:
1. Keep it 3-4 lines maximum.
2. Use clear professional language.
3. Focus on technical strengths, projects, learning attitude, and career potential.
4. Do not use overly dramatic words.
5. Make it suitable for internships, software roles, and student resumes.

Student Objective:
{objective}

Student Skills:
{skills}

Return only the improved summary text.
"""

    try:
        response = model.generate_content(prompt)
        text = response.text.strip()
        return text if text else objective
    except Exception as e:
        print(f"[Summary Generation Error] {e}")
        return objective if objective else f"Computer Science student skilled in {skills}."


# =========================
# Improve Project Description
# =========================
def improve_project_description(project_text):
    """
    Convert a raw project description into professional resume-style bullet points.
    Input: plain textarea text
    Output: improved plain text with bullet-style lines
    """
    if not project_text:
        return ""

    model = _get_model()
    if not model:
        return project_text

    prompt = f"""
You are an expert technical resume writer.

Convert the following student project description into professional, ATS-friendly resume bullet points.

Rules:
1. Keep the meaning of the original project.
2. Improve grammar and professionalism.
3. Use strong action verbs like Developed, Built, Implemented, Designed, Integrated.
4. Keep it concise and suitable for a student resume.
5. Output only improved bullet points in plain text.
6. Do not add markdown symbols.

Student Project Description:
{project_text}
"""

    try:
        response = model.generate_content(prompt)
        text = response.text.strip()
        return text if text else project_text
    except Exception as e:
        print(f"[Project Description Error] {e}")
        return project_text