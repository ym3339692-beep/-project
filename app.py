import os
import tempfile
import streamlit as st
from pdf_reader import read_pdf
from file_reader import read_file
from summarize import summarize
from questions import generate_review_questions
from words import explain_words

st.set_page_config(page_title="Smart Study Assistant", page_icon="📚")
st.title("Smart Study Assistant")

uploaded = st.file_uploader("ارفع ملف PDF او DOCX او TXT", type=["pdf", "docx", "txt"])

if uploaded:
    suffix = os.path.splitext(uploaded.name)[1]
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        tmp.write(uploaded.getvalue())
        path = tmp.name

    try:
        if suffix.lower() == ".pdf":
            text = read_pdf(path)
        else:
            text = read_file(path)
    except Exception as e:
        st.error(f"حصل خطأ في قراءة الملف: {e}")
        text = ""

    if text:
        st.success(f"تم قراءة الملف: {len(text)} حرف")
        st.text_area("النص المستخرج", text[:2000], height=200)

        action = st.radio("عايز تعمل ايه؟", ["تلخيص", "أسئلة مراجعة", "شرح كلمات صعبة"])

        if st.button("تنفيذ"):
            with st.spinner("جاري المعالجة..."):
                try:
                    if action == "تلخيص":
                        result = summarize(text[:8000])
                    elif action == "أسئلة مراجعة":
                        result = generate_review_questions(text[:8000])
                    else:
                        result = explain_words(text[:8000])
                    st.success("تم")
                    st.write(result)
                except Exception as e:
                    st.error(f"حصل خطأ: {e}") 
