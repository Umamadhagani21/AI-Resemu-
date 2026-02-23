import streamlit as st
from datetime import datetime

# ===============================
# PAGE CONFIG
# ===============================
st.set_page_config(page_title="AI Resume Builder", page_icon="📄", layout="wide")

# ===============================
# SESSION STATE
# ===============================
if "data" not in st.session_state:
    st.session_state.data = {}

# ===============================
# FUNCTIONS
# ===============================
def generate_resume(data):
    return f"""
==============================
        {data['name']}
==============================
Email: {data['email']}
Phone: {data['phone']}
LinkedIn: {data['linkedin']}
GitHub: {data['github']}

🎯 Objective
Aspiring {data['job_role']} with strong skills in {', '.join(data['skills'])}.
Passionate about building impactful solutions.

🎓 Education
{data['education']}

🛠 Skills
{', '.join(data['skills'])}

📂 Projects
{chr(10).join(['- ' + p for p in data['projects']])}

💼 Experience
{data['experience'] if data['experience'] else "Fresher"}

Generated on {datetime.now().date()}
"""

def generate_cover_letter(data):
    return f"""
Dear Hiring Manager,

I am excited to apply for the position of {data['job_role']}.
With skills in {', '.join(data['skills'])}, I can contribute effectively.

My projects such as {', '.join(data['projects'])} strengthened my technical abilities.

I am eager to join your organization and grow professionally.

Sincerely,
{data['name']}
{data['email']}
{data['phone']}
"""

def generate_portfolio(data):
    skills_html = "".join([f"<li>{s}</li>" for s in data['skills']])
    projects_html = "".join([f"<li>{p}</li>" for p in data['projects']])

    return f"""
<!DOCTYPE html>
<html>
<head>
<title>{data['name']} Portfolio</title>
<style>
body {{font-family: Arial; background:#f4f4f4; padding:40px;}}
.card {{background:white; padding:20px; margin-bottom:20px; border-radius:10px;}}
</style>
</head>
<body>

<div class="card">
<h1>{data['name']}</h1>
<p>Email: {data['email']}</p>
<p>LinkedIn: {data['linkedin']}</p>
<p>GitHub: {data['github']}</p>
</div>

<div class="card">
<h2>Career Objective</h2>
<p>Aspiring {data['job_role']} skilled in {', '.join(data['skills'])}.</p>
</div>

<div class="card">
<h2>Skills</h2>
<ul>{skills_html}</ul>
</div>

<div class="card">
<h2>Projects</h2>
<ul>{projects_html}</ul>
</div>

</body>
</html>
"""

# ===============================
# SIDEBAR NAVIGATION
# ===============================
st.sidebar.title("📌 Navigation")
menu = st.sidebar.radio("Go to", ["Home", "Build Resume", "Preview & Download"])

# ===============================
# HOME PAGE
# ===============================
if menu == "Home":
    st.title("🤖 AI Resume & Portfolio Builder")
    st.write("""
    This AI-powered tool helps students create:
    - 📄 Professional Resume
    - ✉️ Cover Letter
    - 🌐 Portfolio Website

    Perfect for internships & job applications.
    """)

# ===============================
# BUILD RESUME PAGE
# ===============================
elif menu == "Build Resume":
    st.title("📝 Enter Your Details")

    with st.form("resume_form"):
        name = st.text_input("👤 Full Name")
        email = st.text_input("📧 Email")
        phone = st.text_input("📱 Phone")
        linkedin = st.text_input("🔗 LinkedIn URL")
        github = st.text_input("💻 GitHub URL")
        education = st.text_area("🎓 Education")
        skills = st.text_input("🛠 Skills (comma separated)")
        projects = st.text_area("📂 Projects (comma separated)")
        experience = st.text_area("💼 Experience")
        job_role = st.text_input("🎯 Target Job Role")

        submitted = st.form_submit_button("Generate Documents")

        if submitted:
            st.session_state.data = {
                "name": name,
                "email": email,
                "phone": phone,
                "linkedin": linkedin,
                "github": github,
                "education": education,
                "skills": [s.strip() for s in skills.split(",") if s.strip()],
                "projects": [p.strip() for p in projects.split(",") if p.strip()],
                "experience": experience,
                "job_role": job_role,
            }

            st.success("✅ Data saved! Go to 'Preview & Download'.")

# ===============================
# PREVIEW PAGE
# ===============================
elif menu == "Preview & Download":
    st.title("📄 Preview & Download")

    if not st.session_state.data:
        st.warning("⚠️ Please fill details first.")
    else:
        data = st.session_state.data

        resume = generate_resume(data)
        cover_letter = generate_cover_letter(data)
        portfolio = generate_portfolio(data)

        st.subheader("📄 Resume Preview")
        st.text(resume)

        st.subheader("✉️ Cover Letter Preview")
        st.text(cover_letter)

        st.subheader("🌐 Portfolio Preview")
        st.components.v1.html(portfolio, height=400, scrolling=True)

        # Download buttons
        st.download_button("⬇️ Download Resume", resume, file_name="resume.txt")
        st.download_button("⬇️ Download Cover Letter", cover_letter, file_name="cover_letter.txt")
        st.download_button("⬇️ Download Portfolio", portfolio, file_name="portfolio.html")
        