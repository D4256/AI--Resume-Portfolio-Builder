# AI Resume & Portfolio Builder

AI Resume & Portfolio Builder is a Flask-based web application that helps students and job seekers create professional resumes and personal portfolio pages using Artificial Intelligence. The system collects user details such as education, skills, projects, and experience, improves resume content using Gemini AI, calculates a basic ATS score, and generates multiple resume templates along with a portfolio webpage.

---

## 🚀 Features

* **AI-Powered Resume Summary Generation**

  * Improves the professional summary/objective using Gemini AI.
* **Project Description Enhancement**

  * Converts raw project text into more professional resume-ready content.
* **Multiple Resume Templates**

  * Professional Resume
  * Modern Resume
  * Classic Resume
* **Portfolio Website Generation**

  * Generates a personal portfolio webpage from the same resume data.
* **ATS Analysis**

  * Provides ATS score and resume feedback.
* **Export Options**

  * Download resume as **PDF**
  * Download resume as **DOCX**
* **User-Friendly Form**

  * Single form for personal details, education, skills, projects, experience, and achievements.

---

## 🛠️ Technologies Used

### Frontend

* HTML5
* Tailwind CSS
* Jinja2 Templates

### Backend

* Python
* Flask

### AI / Resume Enhancement

* Google Gemini API (`google-generativeai`)

### File Export

* `xhtml2pdf` for PDF generation
* `python-docx` for DOCX generation

---

## 📂 Project Structure

```bash
AI-Resume-Portfolio-Builder/
│
├── app.py
├── llm.py
├── ats.py
├── portfolio.py
├── generate_pdf.py
├── generate_docx.py
├── requirements.txt
├── README.md
│
├── templates/
│   ├── index.html
│   ├── form.html
│   ├── resume_profession.html
│   ├── resume_modern.html
│   ├── resume_classic.html
│   └── portfolio_modern.html
│
├── static/
│   └── generated/
│       ├── resume.pdf
│       └── resume.docx
│
└── screenshots/
```

---

## ⚙️ How It Works

1. User opens the homepage.
2. User chooses a resume template or clicks **Create Resume**.
3. User fills in personal, academic, and project details in the form.
4. Flask sends the data to the backend.
5. Gemini AI improves the summary and project descriptions.
6. ATS score and feedback are generated.
7. Resume is rendered in the selected template.
8. User can:

   * Preview resume
   * Download PDF
   * Download DOCX
   * Generate portfolio webpage

---

## 🖥️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/your-username/AI-Resume-Portfolio-Builder.git
cd AI-Resume-Portfolio-Builder
```

### 2. Create virtual environment (optional but recommended)

```bash
python -m venv venv
```

#### Activate environment

**Windows**

```bash
venv\Scripts\activate
```

**Mac/Linux**

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Gemini API key

Create an environment variable named `GEMINI_API_KEY`.

**Windows (PowerShell):**

```powershell
$env:GEMINI_API_KEY="your_api_key_here"
```

**Windows (Command Prompt):**

```cmd
set GEMINI_API_KEY=your_api_key_here
```

**Linux / Mac:**

```bash
export GEMINI_API_KEY="your_api_key_here"
```

### 5. Run the Flask app

```bash
python app.py
```

### 6. Open in browser

```bash
http://127.0.0.1:5000/
```

---

## 📌 Main Modules

### `app.py`

Main Flask application that handles routes for:

* homepage
* form page
* resume generation
* portfolio generation
* PDF download
* DOCX download

### `llm.py`

Handles AI-powered content improvement:

* professional summary enhancement
* project description improvement

### `ats.py`

Calculates ATS score and generates feedback based on resume content.

### `generate_pdf.py`

Converts resume HTML templates into downloadable PDF files.

### `generate_docx.py`

Generates Word `.docx` resumes from user input.

### `portfolio.py`

Creates structured portfolio data from form inputs and sends it to the portfolio template.

---

## 📄 Resume Templates

The project currently supports three resume templates:

1. **Professional Resume**

   * Corporate and ATS-friendly design

2. **Modern Resume**

   * Stylish and visually attractive layout

3. **Classic Resume**

   * Minimal, clean, and formal format

---

## 📷 Screenshots

Add screenshots of your project here.

Example:

* Homepage
* Resume form
* Resume preview
* Portfolio preview

---

## 🎯 Future Improvements

* Job-role based resume customization
* Keyword matching with uploaded job description
* Login and save multiple resumes
* Portfolio theme switching
* Better ATS analysis with more scoring factors
* Deployment on Render / Railway / PythonAnywhere

---

## 👨‍💻 Author

**Dinesh Kumar**
B.Tech CSE Student
Government Engineering College Palamu

GitHub: https://github.com/D4256

---

## 📜 License

This project is developed for educational and learning purposes. You may modify and use it for academic or personal portfolio projects.
