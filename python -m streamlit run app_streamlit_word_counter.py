import streamlit as st
import re

st.title("Annual Report Word Counter")

st.write("Upload your annual report (TXT) and enter keywords to count.")

# File uploader
uploaded_file = st.file_uploader("Upload Annual Report (.txt only)", type=["txt"])

# Input keywords
keywords_input = st.text_area(
    "Enter keywords (separate by commas)", 
    "sustainability, employee, training, safety"
)

if uploaded_file is not None:
    # Read file content
    text = uploaded_file.read().decode("utf-8", errors="ignore")
    total_words = len(text.split())

    st.subheader("Total Words in Report")
    st.write(total_words)

    # Prepare keywords
    keywords = [kw.strip().lower() for kw in keywords_input.split(",") if kw.strip()]

    st.subheader("Keyword Counts")
    results = {}
    for kw in keywords:
        pattern = r"\b" + re.escape(kw) + r"\b"
        count = len(re.findall(pattern, text.lower()))
        results[kw] = count

    st.table(list(results.items()))
