def generate_portfolio_content(data):
    return {
        "name": data.get("name", ""),
        "email": data.get("email", ""),
        "phone": data.get("phone", ""),
        "linkedin": data.get("linkedin", ""),
        "github": data.get("github", ""),
        "intro": f"Hi, I am {data.get('name', '')}. I am passionate about technology, development, and solving real-world problems through innovative software solutions.",
        "education": data.get("education", ""),
        "skills": data.get("skills", ""),
        "projects": data.get("projects", ""),
        "experience": data.get("experience", ""),
        "achievements": data.get("achievements", "")
    }