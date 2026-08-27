import streamlit as st
from pdf_reader import extract_text_from_pdf
from ai_generator import(
generate_summary, 
generate_quiz,
generate_flashcards,
generate_revision
)
st.title("🤖 AI Study Assistant")

st.write("Upload your study material and turn it into useful revision material.")

uploaded_file = st.file_uploader(
    "Upload your PDF",
    type=["pdf"]
)

if uploaded_file:
    st.success("PDF uploaded successfully!")

    text = extract_text_from_pdf(uploaded_file)

    st.subheader("Extracted Text")

    st.text_area(
        "PDF Content",
        text,
        height=400
    )
if st.button("Generate Summary"):

    with st.spinner("Generating summary..."):

        summary = generate_summary(text)

    st.subheader("📄 Summary")

    st.write(summary)
    st.download_button(
    label="📥 Download Summary",
    data=summary,
    file_name="summary.txt",
    mime="text/plain"
)

if st.button("Generate Quiz"):

    with st.spinner("Creating quiz..."):

        quiz = generate_quiz(text)

    st.subheader("❓ Quiz")

    st.write(quiz)
    st.download_button(
    label="📥 Download Quiz",
    data=quiz,
    file_name="quiz.txt",
    mime="text/plain"
)
if st.button("Generate Flashcards"):

    with st.spinner("Creating flashcards..."):

        flashcards = generate_flashcards(text)

    st.subheader("🧠 Flashcards")

    st.write(flashcards)
    st.download_button(
    label="📥 Download Flashcards",
    data=flashcards,
    file_name="flashcards.txt",
    mime="text/plain"
)

if st.button("Generate Revision Material"):

    with st.spinner("Creating revision material..."):

        revision = generate_revision(text)

    st.subheader("🔄 Revision Material")

    st.write(revision)
    st.download_button(
    label="📥 Download Revision",
    data=revision,
    file_name="revision.txt",
    mime="text/plain"
)