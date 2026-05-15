import streamlit as st
from fpdf import FPDF

st.title("AI Resume Generator")

name = st.text_input("Enter Name")
email = st.text_input("Enter Email")
phone = st.text_input("Enter Phone Number")
skills = st.text_area("Enter Skills")
hobbies = st.text_area("Enter Hobbies")
education = st.text_area("Enter Education Details")
language = st.text_area("Enter Languages Known")
experience = st.text_area("Enter Experience (Optional)")

if st.button("Generate Resume"):

    if name == "" or email == "":
        st.error("Please fill required fields")

    else:
        resume_text = f"""
-------------------------
        RESUME
-------------------------

Name: {name}
Email: {email}
Phone: {phone}

Skills:
{skills}

Hobbies:
{hobbies}

Education:
{education}

Languages Known:
{language}

Experience:
{experience}
        """
        uploaded_file = st.file_uploader("Upload Profile Photo", type=["jpg","png","jpeg"])
        
        template = st.selectbox(
    "Choose Resume Template",
    ["Professional", "Modern", "Student"])
        st.download_button(
    "Download as Text",
    resume_text,
    file_name="resume.txt"
)
        st.balloons()
        st.progress(80)
        st.write("Resume completion progress")

        st.subheader("Generated Resume")
        st.text(resume_text)

        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", size=12)

        for line in resume_text.split('\n'):
            pdf.multi_cell(0, 10, line)

        pdf.output("resume.pdf")

        with open("resume.pdf", "rb") as file:
            st.download_button(
                label="Download Resume PDF",
                data=file,
                file_name="resume.pdf",
                mime="application/pdf"
            )