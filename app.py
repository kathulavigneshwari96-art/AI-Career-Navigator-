import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from collections import Counter

st.title("AI Career Navigator")

df = pd.read_csv("data/jobs.csv", encoding="utf-8-sig")


roadmaps = {
     "Data Analyst": [
        "Learn Excel",
        "Learn SQL",
        "Learn Python",
        "Learn Pandas",
        "Learn Power BI/Tableau",
        "Build Data Analysis Projects"
    ],

    "Business Analyst": [
        "Learn Excel",
        "Learn SQL",
        "Learn Power BI",
        "Learn Requirement Gathering",
        "Learn Business Analysis",
        "Build Case Studies"
    ],

    "Data Scientist": [
        "Learn Python",
        "Learn Statistics",
        "Learn Pandas & NumPy",
        "Learn Machine Learning",
        "Learn Deep Learning",
        "Build Data Science Projects"
    ],

    "AI ML Engineer": [
        "Learn Python",
        "Learn Machine Learning",
        "Learn Deep Learning",
        "Learn TensorFlow/PyTorch",
        "Build AI Projects",
        "Learn Model Deployment"
    ],

    "AI Engineer": [
        "Learn Python",
        "Learn NLP",
        "Learn Transformers",
        "Learn LLMs",
        "Learn Prompt Engineering",
        "Build Generative AI Projects"
    ],

    "ML Engineer": [
        "Learn Python",
        "Learn Machine Learning",
        "Learn TensorFlow/PyTorch",
        "Learn MLOps",
        "Learn Docker",
        "Deploy ML Models"
    ],

    "Software Developer": [
        "Learn Programming Fundamentals",
        "Learn Data Structures",
        "Learn OOP",
        "Learn Git & GitHub",
        "Build Software Projects"
    ],

    "Frontend Developer": [
        "Learn HTML",
        "Learn CSS",
        "Learn JavaScript",
        "Learn React",
        "Build Responsive Websites"
    ],

    "Backend Developer": [
        "Learn Python/Java",
        "Learn SQL",
        "Learn REST APIs",
        "Learn Django/Spring Boot",
        "Build Backend Projects"
    ],

    "Full Stack Developer": [
        "Learn HTML/CSS/JavaScript",
        "Learn React",
        "Learn Backend Development",
        "Learn Databases",
        "Build Full Stack Projects"
    ],

    "DevOps Engineer": [
        "Learn Linux",
        "Learn Git",
        "Learn Docker",
        "Learn Kubernetes",
        "Learn CI/CD",
        "Learn AWS"
    ],

    "Cloud Engineer": [
        "Learn AWS",
        "Learn Azure/GCP",
        "Learn Networking",
        "Learn Terraform",
        "Learn Docker",
        "Build Cloud Projects"
    ],

    "Cybersecurity Analyst": [
        "Learn Networking",
        "Learn Linux",
        "Learn Cyber Security Fundamentals",
        "Learn Vulnerability Assessment",
        "Learn SIEM Tools",
        "Practice Security Labs"
    ]

    }


menu = st.sidebar.selectbox(
    "Choose Feature",
      [
        "Role Matcher",
        "Skill Gap Analyzer",
        "Career Roadmap",
        "Skill Frequency Graph",
        "Resume Analyzer"

    ]
)

if menu == "Role Matcher":

    st.header("Role Matcher")

    user_skills = st.text_input(
        "Enter Skills (comma separated)"
    )

    if st.button("Match Roles"):

        user_skills = [
            skill.strip().lower()
            for skill in user_skills.split(",")
        ]

        results = []

        for _, row in df.iterrows():

            role = row["Role"]

            role_skills = [
                skill.strip().lower()
                for skill in row["Skills"].split(",")
            ]

            matched = set(user_skills) & set(role_skills)

            score = (
                len(matched) / len(role_skills)
            ) * 100

            results.append((role, round(score, 2)))

        results.sort(
            key=lambda x: x[1],
            reverse=True
        )

        st.subheader("Top Matching Roles")

        for role, score in results[:5]:
            st.write(f"{role} - {score}%")

elif menu == "Skill Gap Analyzer":

    st.header("Skill Gap Analyzer")

    user_skills = st.text_input(
        "Enter Your Skills (comma separated)"
    )

    target_role = st.text_input(
        "Enter Target Role"
    )

    if st.button("Analyze Gap"):

        user_skills = set(
            skill.strip().lower()
            for skill in user_skills.split(",")
        )

        role_found = False

        for _, row in df.iterrows():

            if row["Role"].lower() == target_role.lower():

                role_found = True

                role_skills = set(
                    skill.strip().lower()
                    for skill in row["Skills"].split(",")
                )

                missing_skills = role_skills - user_skills

                matched_skills = role_skills & user_skills

                score = (
                    len(matched_skills)
                    / len(role_skills)
                ) * 100

                st.success(
                    f"Readiness Score: {score:.2f}%"
                )

                st.subheader("Missing Skills")

                for skill in missing_skills:
                    st.write("•", skill)

                break

        if not role_found:
            st.error("Role not found!")
elif menu == "Career Roadmap":

    st.header("Career Roadmap")

    role = st.selectbox(
        "Select Role",
        list(roadmaps.keys())
    )

    if st.button("Generate Roadmap"):

        st.subheader(f"Roadmap for {role}")

        for i, step in enumerate(
            roadmaps[role],
            start=1
        ):
            st.write(f"Step {i}: {step}")
    role = st.selectbox(
        "Select Role",
        list(roadmaps.keys())
    )

    if st.button("Generate Roadmap"):

        st.subheader(f"Roadmap for {role}")
        for i, step in enumerate(roadmaps[role], start=1):
            st.write(f"Step {i}: {step}") 

elif menu == "Skill Frequency Graph":

    st.header("Top 10 Most Demanded Skills")

    all_skills = []

    for skills in df["Skills"]:
        skill_list = skills.split(",")

        for skill in skill_list:
            all_skills.append(skill.strip())

    skill_counts = Counter(all_skills)

    top_skills = skill_counts.most_common(10)

    skills = [item[0] for item in top_skills]
    counts = [item[1] for item in top_skills]

    fig, ax = plt.subplots(figsize=(10, 5))

    ax.bar(skills, counts)

    ax.set_title("Top 10 Most Demanded Skills")
    ax.set_xlabel("Skills")
    ax.set_ylabel("Frequency")

    plt.xticks(rotation=45)

    st.pyplot(fig)
elif menu == "Resume Analyzer":

    st.header("Resume Analyzer")

    uploaded_file = st.file_uploader(
        "Upload Resume PDF",
        type=["pdf"]
    )

    if uploaded_file is not None:

        import pdfplumber

        # Extract Resume Text
        text = ""

        with pdfplumber.open(uploaded_file) as pdf:

            for page in pdf.pages:

                page_text = page.extract_text()

                if page_text:
                    text += page_text + "\n"

        st.success("Resume uploaded successfully!")

        # Detect Skills
        all_skills = set()

        for skills in df["Skills"]:

            for skill in skills.split(","):

                all_skills.add(
                    skill.strip().lower()
                )

        resume_text = text.lower()

        detected_skills = []

        for skill in all_skills:

            if skill in resume_text:

                detected_skills.append(skill)

        # Display Detected Skills
        st.subheader("Detected Skills")

        if detected_skills:

            for skill in sorted(detected_skills):

                st.write("✓", skill)

        else:

            st.warning(
                "No skills detected in resume."
            )

        # Role Matching
        role_scores = {}

        for _, row in df.iterrows():

            role = row["Role"]

            required_skills = [
                skill.strip().lower()
                for skill in row["Skills"].split(",")
            ]

            matched = len(
                set(required_skills)
                &
                set(detected_skills)
            )

            role_scores[role] = max(
                role_scores.get(role, 0),
                matched
            )

        sorted_roles = sorted(
            role_scores.items(),
            key=lambda x: x[1],
            reverse=True
        )

        # Top Matching Roles
        st.subheader("Top Matching Roles")

        for role, score in sorted_roles[:5]:

            st.write(
                f"{role} - {score} matching skills"
            )

        # Best Role
        best_role = sorted_roles[0][0]

        st.success(
            f"Best Matching Role: {best_role}"
        )

        # Missing Skills
        role_skills = set()

        for _, row in df.iterrows():

            if row["Role"] == best_role:

                role_skills = set(
                    skill.strip().lower()
                    for skill in row["Skills"].split(",")
                )

                break

        missing_skills = (
            role_skills
            -
            set(detected_skills)
        )

        st.subheader("Missing Skills")

        if missing_skills:

            for skill in missing_skills:

                st.write("•", skill)

        else:

            st.success(
                "No skill gaps found!"
            )

        # Resume Score
        score = (
            len(
                role_skills
                &
                set(detected_skills)
            )
            /
            len(role_skills)
        ) * 100

        st.info(
            f"Resume Score: {score:.2f}%"
        )
 # Personalized Career Roadmap

        if best_role in roadmaps:

            st.subheader(
                f"Personalized Career Roadmap for {best_role}"
            )

            step_no = 1

            for step in roadmaps[best_role]:

                step_lower = step.lower()

                already_known = False

                for skill in detected_skills:

                    if skill in step_lower:

                        already_known = True
                        break

                if already_known:

                    st.write(
                        f"✓ {step} (Already Learned)"
                    )

                else:

                    st.write(
                        f"➡ Step {step_no}: {step}"
                    )

                    step_no += 1