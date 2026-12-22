import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from profile import StudentProfile
from assessment import SkillAssessment
from recommender import CareerRecommender
from courses import CourseRecommender
from analytics import CareerAnalytics

st.set_page_config(page_title="AI Career Guidance System", page_icon="🎓", layout="wide")

DATA_PATH = "career_dataset.csv"

@st.cache_resource
def load_recommender():
    data = pd.read_csv(DATA_PATH)
    model = CareerRecommender()
    model.train(data)
    return model, data

st.title("🎓 AI Career Guidance & Skill Recommendation System")
st.write("Discover career paths that match your education, skills, and interests.")

try:
    recommender, dataset = load_recommender()
except Exception as exc:
    st.error(f"Could not load the career dataset: {exc}")
    st.info("Make sure career_dataset.csv is in the same folder as app.py.")
    st.stop()

with st.form("student_form"):
    st.subheader("1. Student Profile")
    name = st.text_input("Full name")
    education = st.selectbox("Education level", ["Intermediate", "Bachelor's", "Master's", "Other"])
    field = st.text_input("Current field / major", placeholder="e.g. Computer Science")
    experience = st.selectbox("Experience level", ["Beginner", "Intermediate", "Advanced"])

    st.subheader("2. Skills Assessment")
    skill_options = [
        "Python", "Programming", "Data Analysis", "Machine Learning",
        "Communication", "Problem Solving", "Mathematics", "Design",
        "Creativity", "Writing", "Research", "Leadership",
        "Networking", "Cybersecurity", "Web Development"
    ]
    skills = st.multiselect("Select your skills", skill_options)
    interests = st.multiselect(
        "Select your interests",
        ["Artificial Intelligence", "Data Science", "Software Development",
         "Business", "Design", "Cybersecurity", "Research", "Education"]
    )
    submitted = st.form_submit_button("Recommend Careers")

if submitted:
    if not name.strip():
        st.warning("Please enter your name.")
        st.stop()
    if not skills and not interests:
        st.warning("Please select at least one skill or interest.")
        st.stop()

    student = StudentProfile(name, education, field, experience, skills, interests)
    assessment = SkillAssessment(skills, interests)
    profile_text = student.to_text() + " " + assessment.to_text()

    recommendations = recommender.recommend(profile_text, top_n=3)

    st.success(f"Career recommendations for {name}")
    st.subheader("Your Profile")
    st.write(student.to_dict())

    st.subheader("3. Recommended Careers")
    result_df = pd.DataFrame(recommendations, columns=["Career", "Match Score"])
    result_df["Match Score"] = (result_df["Match Score"] * 100).round(1)
    st.dataframe(result_df, use_container_width=True)

    st.subheader("4. Suggested Learning Resources")
    course_recommender = CourseRecommender()
    for career, score in recommendations:
        st.markdown(f"**{career}**")
        for course in course_recommender.get_courses(career):
            st.write(f"- {course}")

    st.subheader("5. Career Match Visualization")
    fig = CareerAnalytics.plot_matches(result_df)
    st.pyplot(fig)
    plt.close(fig)

    st.caption("Note: These recommendations are educational guidance, not a guarantee of employment.")
