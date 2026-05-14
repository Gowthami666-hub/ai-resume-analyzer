import streamlit as st
import pdfplumber
import pytesseract
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import matplotlib.pyplot as plt


# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Resume Analyzer & Job Matcher",
    page_icon="🤖",
    layout="wide"
)

# ---------------- TITLE ----------------
st.title("🤖 AI Resume Analyzer & Job Matcher")
st.markdown("Analyze ATS Score, Skills, and Job Compatibility")

# ---------------- INPUT ----------------
uploaded_file = st.file_uploader("📄 Upload Resume (PDF)", type=["pdf"])
job_desc = st.text_area("🧾 Paste Job Description")

# ---------------- CLEAN TEXT ----------------
def clean_text(text):
    text = text.lower()
    text = re.sub(r'\n', ' ', text)
    text = re.sub(r'[^a-zA-Z0-9 ]', ' ', text)
    text = re.sub(r'\s+', ' ', text)
    return text

# ---------------- EXTRACT TEXT ----------------
def extract_text(file):
    text = ""

    try:
        with pdfplumber.open(file) as pdf:
            for page in pdf.pages:
                t = page.extract_text()
                if t:
                    text += t + " "
    except Exception as e:
        st.error(f"PDF Error: {e}")

    # OCR fallback
    if not text.strip():
        try:
            file.seek(0)
            with pdfplumber.open(file) as pdf:
                for page in pdf.pages:
                    img = page.to_image(resolution=300).original
                    text += pytesseract.image_to_string(img)
        except Exception as e:
            st.error(f"OCR Error: {e}")

    return clean_text(text)

# ---------------- SKILLS DB ----------------
skills_db = [
    "python","java","c++","sql","html","css","javascript","react",
    "django","flask","machine learning","deep learning","tensorflow",
    "pandas","numpy","opencv","nlp","data analysis","power bi",
    "tableau","aws","docker","kubernetes","git","github","linux",
    "mongodb","mysql","firebase","rest api","hadoop","kafka","scala"
]

# ---------------- SKILL EXTRACTION ----------------
def extract_skills(text):
    found = []
    for skill in skills_db:
        if f" {skill} " in f" {text} ":
            found.append(skill)
    return list(set(found))

# ---------------- ATS SCORE ----------------
def calculate_ats(text, skills):
    score = len(skills) * 4

    bonus_keywords = ["project","internship","experience","github","certification","achievement"]

    for word in bonus_keywords:
        if word in text:
            score += 5

    return min(score, 100)

# ---------------- ROLE PREDICTION ----------------
def predict_role(skills):
    skills = [s.lower() for s in skills]

    if "machine learning" in skills or "tensorflow" in skills:
        return "AI / ML Engineer"
    elif "react" in skills or "javascript" in skills:
        return "Frontend Developer"
    elif "django" in skills or "flask" in skills:
        return "Backend Developer"
    elif "sql" in skills or "data analysis" in skills:
        return "Data Analyst"
    else:
        return "Software Developer"

# ---------------- JOB MATCHING ----------------
def job_match(resume_text, job_desc):
    if not job_desc.strip():
        return 0, [], []

    job_desc = clean_text(job_desc)

    vectorizer = TfidfVectorizer(stop_words='english')
    vectors = vectorizer.fit_transform([resume_text, job_desc])

    similarity = cosine_similarity(vectors[0], vectors[1])[0][0]
    similarity_score = similarity * 100

    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(job_desc)

    matched = list(set(resume_skills) & set(jd_skills))
    missing = list(set(jd_skills) - set(resume_skills))

    skill_score = (len(matched) / len(jd_skills) * 100) if jd_skills else 0

    final_score = (0.7 * skill_score + 0.3 * similarity_score)

    return round(final_score, 2), matched, missing

# ---------------- FEEDBACK ----------------
def generate_feedback(ats, skills, text):
    feedback = []

    if ats >= 80:
        feedback.append("Excellent resume with strong ATS optimization.")
    elif ats >= 50:
        feedback.append("Good resume but needs improvements.")
    else:
        feedback.append("Resume needs major improvement.")

    if len(skills) < 5:
        feedback.append("Add more technical skills.")

    if "github" not in text:
        feedback.append("Add GitHub profile/projects.")

    if "project" not in text:
        feedback.append("Mention more projects with impact.")

    return feedback

# ---------------- MAIN ----------------
if uploaded_file:

    resume_text = extract_text(uploaded_file)

    if resume_text.strip():

        skills = extract_skills(resume_text)
        ats_score = calculate_ats(resume_text, skills)
        role = predict_role(skills)
        feedback = generate_feedback(ats_score, skills, resume_text)

        col1, col2 = st.columns(2)

        # LEFT PANEL
        with col1:
            st.subheader("📄 Resume Preview")
            st.text(resume_text[:2500])

            st.subheader("🧩 Skills Detected")
            if skills:
                for s in skills:
                    st.success(s)
            else:
                st.warning("No skills detected")

        # RIGHT PANEL
        with col2:
            st.subheader("📊 ATS Score")
            st.progress(int(ats_score))
            st.write(f"### {ats_score}/100")

            if ats_score >= 80:
                st.success("Strong Resume")
            elif ats_score >= 50:
                st.warning("Average Resume")
            else:
                st.error("Weak Resume")

            st.subheader("💼 Suggested Role")
            st.info(role)

            st.subheader("🧠 AI Feedback")
            for f in feedback:
                st.write("✔", f)

        # SECTION CHECK
        st.subheader("📚 Resume Sections")
        sections = ["education","skills","projects","experience"]
        cols = st.columns(4)

        for i, sec in enumerate(sections):
            with cols[i]:
                if sec in resume_text:
                    st.success(sec.title())
                else:
                    st.error(sec.title())

        # SKILL CHART
        if skills:
            st.subheader("📈 Skill Analysis")
            fig, ax = plt.subplots()
            ax.bar(skills, [10]*len(skills))
            plt.xticks(rotation=45)
            st.pyplot(fig)

        # JOB MATCHING
        st.subheader("🎯 Job Matching")

        if job_desc:

            match_score, matched, missing = job_match(resume_text, job_desc)

            st.progress(int(match_score))
            st.write(f"## Match Score: {match_score}%")

            # SAFE PIE CHART
            if 0 < match_score < 100:
                fig2, ax2 = plt.subplots()
                ax2.pie([match_score, 100-match_score],
                        labels=["Matched","Missing"],
                        autopct="%1.1f%%")
                st.pyplot(fig2)

            st.subheader("✔ Matched Skills")
            for s in matched:
                st.success(s)

            st.subheader("❌ Missing Skills")
            if missing:
                for s in missing:
                    st.error(s)
            else:
                st.success("No missing skills")

        else:
            st.info("Paste Job Description to enable matching")

    else:
        st.error("Could not extract text from PDF")