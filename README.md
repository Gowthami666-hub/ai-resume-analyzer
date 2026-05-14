# 🤖 AI Resume Analyzer & Job Matcher

An AI-powered web application that analyzes resumes, calculates ATS scores, extracts skills, and matches resumes with job descriptions using NLP techniques.

---

## 🚀 Overview

This project simulates a real-world **Applicant Tracking System (ATS)** used by companies to filter resumes. It helps users understand how well their resume matches job requirements and provides actionable feedback to improve it.

---

## ✨ Features

- 📄 Upload Resume (PDF format)
- 🧠 Automatic Text Extraction (PDF + OCR fallback)
- 📊 ATS Score Calculation (0–100)
- 🧩 Skill Extraction from Resume
- 💼 Job Role Prediction based on skills
- 🎯 Job Matching with Job Description
- 📈 Skill Visualization using charts
- 💡 AI-based Resume Feedback
- 📚 Resume Section Detection (Education, Skills, Projects, Experience)

---

## 🛠️ Tech Stack

- **Frontend/UI:** Streamlit  
- **Backend:** Python  
- **Libraries Used:**
  - pdfplumber (PDF text extraction)
  - pytesseract (OCR for scanned PDFs)
  - scikit-learn (TF-IDF, Cosine Similarity)
  - matplotlib (visualization)
  - re (text processing)

---

## 🧠 How It Works

1. User uploads a resume (PDF)
2. Text is extracted using:
   - PDF parsing
   - OCR fallback (if needed)
3. Resume is cleaned and processed
4. Skills are detected from predefined dataset
5. ATS score is calculated based on:
   - skills
   - keywords (projects, experience, etc.)
6. Job role is predicted
7. If job description is provided:
   - TF-IDF vectorization is applied
   - Cosine similarity is calculated
   - Matching score is generated
8. Final output includes:
   - ATS Score
   - Suggested Role
   - Matched & Missing Skills
   - Feedback

---

## 📊 Job Matching Logic

- Uses **TF-IDF Vectorization**
- Applies **Cosine Similarity**
- Combines:
  - Skill Matching Score (70%)
  - Text Similarity Score (30%)

---

## ▶️ Run Locally

```bash
# Clone repository
git clone https://github.com/your-username/ai-resume-analyzer.git

# Go to project folder
cd ai-resume-analyzer

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py
