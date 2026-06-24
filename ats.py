def calculate_ats_score(data):
    """
    Calculate a simple ATS score out of 100
    based on resume completeness and important fields.
    """

    score = 0

    # Basic contact details
    if data.get("name"):
        score += 10
    if data.get("email"):
        score += 10
    if data.get("phone"):
        score += 5
    if data.get("linkedin"):
        score += 5
    if data.get("github"):
        score += 5

    # Resume content sections
    if data.get("objective"):
        score += 15
    if data.get("education"):
        score += 15
    if data.get("skills"):
        score += 15
    if data.get("projects"):
        score += 10
    if data.get("experience"):
        score += 5
    if data.get("achievements"):
        score += 5

    # Limit to 100
    return min(score, 100)


def ats_feedback(data):
    """
    Return ATS improvement suggestions as a list.
    """
    feedback = []

    if not data.get("name"):
        feedback.append("Add your full name clearly at the top of the resume.")

    if not data.get("email"):
        feedback.append("Add a professional email address.")

    if not data.get("phone"):
        feedback.append("Add your phone number for recruiter contact.")

    if not data.get("linkedin"):
        feedback.append("Add your LinkedIn profile link to improve professional visibility.")

    if not data.get("github"):
        feedback.append("Add your GitHub profile if you have technical or coding projects.")

    if not data.get("objective"):
        feedback.append("Add a professional summary or career objective.")

    if not data.get("education"):
        feedback.append("Include your education details with college name, degree, and year.")

    if not data.get("skills"):
        feedback.append("Add technical skills relevant to your role, such as programming languages, tools, and frameworks.")

    if not data.get("projects"):
        feedback.append("Add at least 1–2 strong academic or personal projects with technologies used.")

    if not data.get("experience"):
        feedback.append("If you have internship, training, workshop, or practical experience, include it.")

    if not data.get("achievements"):
        feedback.append("Add certifications, coding achievements, or hackathon participation to strengthen the resume.")

    # Extra quality suggestions
    if data.get("skills") and len(data.get("skills", "").split(",")) < 3:
        feedback.append("Try adding more relevant technical skills to improve ATS matching.")

    if data.get("projects") and len(data.get("projects", "").strip()) < 30:
        feedback.append("Expand your project section with more detail, tools used, and impact.")

    if data.get("objective") and len(data.get("objective", "").strip()) < 20:
        feedback.append("Make your professional summary more descriptive and role-focused.")

    if not feedback:
        feedback.append("Your resume looks well-structured for ATS. You can further improve it by tailoring keywords for a specific job role.")

    return feedback