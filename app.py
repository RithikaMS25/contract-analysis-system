import streamlit as st
from extractor import extract_entities
from pdf_reader import extract_text_from_pdf

st.title("Contract Analysis System (PDF + Text)")

st.write("Upload a contract PDF or enter text to extract entities.")

# Option 1: Text input
text_input = st.text_area("Enter Contract Text")

# Option 2: PDF upload
uploaded_file = st.file_uploader("Upload Contract PDF", type=["pdf"])

if st.button("Analyze"):

    if uploaded_file is not None:
        text = extract_text_from_pdf(uploaded_file)

    elif text_input.strip() != "":
        text = text_input

    else:
        st.warning("Please enter text or upload a PDF")
        st.stop()

    result = extract_entities(text)

    st.subheader("Extracted Entities")

    for key, values in result.items():
        st.write(f"**{key}:** {', '.join(values) if values else 'None'}")