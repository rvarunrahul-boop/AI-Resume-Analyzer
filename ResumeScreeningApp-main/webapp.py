import streamlit as st
import pdfplumber
from io import BytesIO
from reportlab.pdfgen import canvas
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# UI

st.title("📄 AI Resume Analyzer")

st.subheader("🤖 AI Powered Resume Screening System")

st.caption(
    "Analyze resumes against job descriptions using NLP and identify matched skills, missing skills, and improvement suggestions."
)

# Upload Files

uploadedJD = st.file_uploader(
    "Upload Job Description",
    type="pdf"
)

uploadedResume = st.file_uploader(
    "Upload Resume",
    type="pdf"
)

click = st.button("Process")

# Read Job Description PDF (All Pages)

try:
    job_description = ""

    with pdfplumber.open(uploadedJD) as pdf:
        for page in pdf.pages:
            text = page.extract_text()

            if text:
                job_description += text + " "

except:
    job_description = ""

# Read Resume PDF (All Pages)

try:
    resume = ""

    with pdfplumber.open(uploadedResume) as pdf:
        for page in pdf.pages:
            text = page.extract_text()

            if text:
            
                resume += text + " "

except:
    resume = ""

# Similarity Logic

def getResult(JD_txt, resume_txt):

    content = [JD_txt, resume_txt]

    cv = CountVectorizer()

    matrix = cv.fit_transform(content)

    similarity_matrix = cosine_similarity(matrix)

    match = similarity_matrix[0][1] * 100

    return match


# Main Processing

if click:

    if job_description == "" or resume == "":
        st.error("Please upload both PDF files.")
    else:

        match = getResult(job_description, resume)
        match = round(match, 2)

        st.subheader("📊 Match Analysis")

        st.write("Match Percentage:", match, "%")

        st.progress(int(match))

        # Candidate Rating

        if match >= 80:
            st.success(
                "✅ Excellent Match! Candidate is highly suitable."
            )

        elif match >= 60:
            st.warning(
                "🟡 Good Match! Candidate meets most requirements."
            )

        else:
            st.error(
                "🔴 Low Match! Candidate may not fit the role."
            )

        # Dynamic Skill Extraction From JD

        common_skills = [
            "Python",
            "Java",
            "SQL",
            "Machine Learning",
            "Deep Learning",
            "Linux",
            "Cloud",
            "NodeJS",
            "Angular",
            "React",
            "MongoDB",
            "Data Structures",
            "Algorithms",
            "Power BI",
            "Excel",
            "Statistics",
            "Pandas",
            "NumPy",
            "Git",
            "Docker"
        ]

        skills = []

        for skill in common_skills:
            if skill.lower() in job_description.lower():
                skills.append(skill)

        matched_skills = []
        missing_skills = []

        for skill in skills:
            if skill.lower() in resume.lower():
                matched_skills.append(skill)

            else:
                missing_skills.append(skill)

        # Resume Score Breakdown

        st.subheader("📈 Resume Score Breakdown")

        keyword_score = int(match)
        technical_score = min(len(matched_skills) * 10, 100)

        resume_strength = int((keyword_score + technical_score) / 2)

        st.write("Keyword Match Score:", keyword_score, "%")
        st.write("Technical Skills Score:", technical_score, "%")
        st.write("Resume Strength Score:", resume_strength, "%")
 
                # ATS Compatibility Score

        st.subheader("📋 ATS Compatibility Score")

        ats_score = 0

        resume_lower = resume.lower()

        if "education" in resume_lower:
            ats_score += 20

        if "skills" in resume_lower:
            ats_score += 20

        if "project" in resume_lower:
            ats_score += 20

        if "certification" in resume_lower:
            ats_score += 20

        if "achievement" in resume_lower:
            ats_score += 20

        st.write("ATS Score:", ats_score, "/100")

        if ats_score >= 80:
            st.success("✅ ATS Friendly Resume")

        elif ats_score >= 60:
            st.warning("🟡 Average ATS Compatibility")

        else:
            st.error("🔴 ATS Optimization Needed")
                # Resume Section Analysis

        st.subheader("📑 Resume Section Analysis")

        sections = [
            "education",
            "skills",
            "project",
            "certification",
            "achievement"
        ]

        for section in sections:

            if section in resume_lower:
                st.success(f"✓ {section.title()} Section Found")

            else:
                st.error(f"✗ {section.title()} Section Missing")    
            

        st.subheader("✅ Detected Skills")
       

        if len(matched_skills) > 0:

            for skill in matched_skills:
                st.success(skill)

        else:
            st.warning(
                "No matching skills found."
            )

        # Missing Skills

        st.subheader("❌ Missing Skills")

        if len(missing_skills) > 0:

            for skill in missing_skills:
                st.error(skill)

        else:
            st.success(
                "No missing skills detected."
            )

        # Suggestions
        st.subheader("📈 Match Score Improvement Opportunities")
        
        if len(missing_skills) > 0:
            

            improvement_map = {
                "Linux": 8,
                "Cloud": 10,
                "NodeJS": 7,
                "Angular": 6,
                "Excel": 4,
                "Docker": 8,
                "React": 7,
                "MongoDB": 6
            }

            for skill in missing_skills[:5]:

                gain = improvement_map.get(skill, 5)

                st.info(
                    f"{skill} → +{gain}% estimated match improvement"
                )

        else:

            st.success(
                "No major improvement opportunities found."
            )

        
        

 

        
            
                 # Smart Resume Advisor

        st.subheader("🤖 Smart Resume Advisor")

        if len(missing_skills) > 0:

            advice = []

            for skill in missing_skills:

                if skill == "Linux":
                    advice.append("Learn Linux commands and build a Linux-based project.")

                elif skill == "Cloud":
                    advice.append("Complete AWS Cloud Practitioner or Azure Fundamentals certification.")

                elif skill == "Angular":
                    advice.append("Build a small Angular project and add it to your resume.")

                elif skill == "NodeJS":
                    advice.append("Create a backend API using NodeJS and Express.")

                elif skill == "Excel":
                    advice.append("Practice Excel dashboards and data analysis.")

                else:
                    advice.append(f"Improve your knowledge in {skill}.")

            for item in advice:
                st.info(item)

        else:
            st.success(
                "Your resume is well aligned with the job description."
            ) 
                # Generate PDF Report

        pdf_buffer = BytesIO()

        pdf = canvas.Canvas(pdf_buffer)

        pdf.drawString(100, 800, "AI Resume Analyzer Report")

        pdf.drawString(100, 760, f"Match Percentage: {match}%")

        pdf.drawString(100, 740, f"Keyword Match Score: {keyword_score}%")

        pdf.drawString(100, 720, f"Technical Skills Score: {technical_score}%")

        pdf.drawString(100, 700, f"Resume Strength Score: {resume_strength}%")

        pdf.drawString(
            100,
            660,
            "Detected Skills: " + ", ".join(matched_skills)
        )

        pdf.drawString(
            100,
            620,
            "Missing Skills: " + ", ".join(missing_skills)
        )

        pdf.save()

        pdf_buffer.seek(0)

        st.download_button(
            label="📄 Download PDF Report",
            data=pdf_buffer,
            file_name="resume_analysis_report.pdf",
            mime="application/pdf"
        )
# Footer

st.caption("Developed and Enhanced by Varun Rahul")