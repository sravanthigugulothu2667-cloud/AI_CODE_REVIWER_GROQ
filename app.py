import streamlit as st
from code_reviewer import review_code

st.set_page_config(page_title="AI Code Reviewer", page_icon="💻")

st.title("💻 AI Code Reviewer using Groq")

language = st.selectbox(
    "Select Programming Language",
    ["Python", "Java", "C++", "C", "JavaScript"]
)

code = st.text_area(
    "Paste your code here",
    height=300
)

if st.button("Review Code"):
    if not code.strip():
        st.warning("Please paste some code.")
    else:
        with st.spinner("Reviewing your code..."):
            result = review_code(code)

        st.success("Review Completed!")
        st.markdown(result)