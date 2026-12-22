
import streamlit as st
import ollama
import PyPDF2

st.title("Resume Analyzer")
st.write("Upload your resume and compare it with a job description.")

# Function to read resume
def read_resume(file):
    pdf = PyPDF2.PdfReader(file)
    text = ""

    for page in pdf.pages:
        text = text + page.extract_text()

    return text


# Function to analyze resume
def check_resume(resume, job):

    prompt = f"""
    Compare this resume with the job description.

    Resume:
    {resume}

    Job Description:
    {job}

    Tell me:

    1. Skills found in the resume
    2. Skills matching the job
    3. Skills missing from the resume
    4. Good points in the resume
    5. Areas that can be improved
    6. Suggestions to improve the resume
    7. Give an estimated match score out of 100.

    
    """

    answer = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return answer["message"]["content"]


# Upload resume
file = st.file_uploader("Upload your resume", type=["pdf"])

# Enter job description
job = st.text_area("Enter job description")

# Analyze button
if st.button("Analyze Resume"):

    if file is None:
        st.warning("Please upload a resume first.")

    elif job.strip() == "":
        st.warning("Please enter a job description.")

    else:
        with st.spinner("Analyzing resume..."):

            try:
                resume = read_resume(file)

                if not resume.strip():
                    st.error("Could not read text from this PDF")

                else:
                    result = check_resume(resume, job)

                    st.subheader("Resume Analysis")
                    st.write(result)

            except Exception as e:
                st.error("Something went wrong:", e)
