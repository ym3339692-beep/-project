import os
import tempfile
import streamlit as st
from pdf_reader import read_pdf
from file_reader import read_file
from summarize import summarize
from questions import generate_review_questions
from words import explain_words

st.title("Smart study Assistant")
uploaded = st.file_uploader("ارفع ملف", type=["pdf", "docx", "txt"])

if uploaded:
    suffix = os.path.splitext(uploaded.name)[1]
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        tmp.write(uploaded.getvalue())
        path = tmp.name

        text = read_pdf(path) if suffix.lower() == ".pdf" else read_file(path)

        action = st.radio("اختار", ["لخّص", "أسئلة", "اشرح الكلمات"])
        if st.button("ابدأ"):
            with st.spinner("جارٍ المعالجة..."):
                        funcs = {"لخّص": summarize, "أسئلة": generate_review_questions, "اشرح الكلمات": explain_words}
                        st.write(funcs[action](text))
