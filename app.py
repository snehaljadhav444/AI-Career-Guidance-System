import streamlit as st

st.title("AI-Based Career Guidance System")
st.write("Apne subjects, interests aur skills select karo, AI Top 3 career suggest karega!")

name = st.text_input("Tera Naam")
interest = st.selectbox("Tera Interest kya hai?", ["Coding", "Design", "Data", "Business"])
skill = st.selectbox("Teri Skill kya hai?", ["Python", "Drawing", "Communication", "Maths"])

if st.button("Suggest Career"):
    if interest == "Coding" and skill == "Python":
        st.success("1. AI Engineer")
        st.success("2. Python Developer")
        st.success("3. Data Analyst")
        st.write("Roadmap: Python -> ML Basics -> Streamlit Projects")
    elif interest == "Design":
        st.success("1. UI/UX Designer")
        st.success("2. Graphic Designer")
        st.success("3. Web Designer")
        st.write("Roadmap: Figma -> HTML/CSS -> Portfolio Projects")
    elif interest == "Data":
        st.success("1. Data Analyst")
        st.success("2. Data Scientist")
        st.success("3. Business Analyst")
        st.write("Roadmap: Excel -> SQL -> Python -> ML")
    else:
        st.success("1. Business Analyst")
        st.success("2. Marketing Manager")
        st.success("3. HR Manager")
        st.write("Roadmap: Communication -> Excel -> Internship")

    st.balloons()