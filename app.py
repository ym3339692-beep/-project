import os
import tempfile
import streamlit as st
from pdf_reader import read_pdf
from file_reader import read_file
from summarize import summarize
from questions import make_questions
from words import explain_words

st.set_page_config(page_title="مساعد المذاكرة", page_icon="📚")
st.title("Smart Stuy Assistant")
st.write("ارفع ملف PDF أو Word أو صورة وهنلخصهولك")

uploaded_file = st.file_uploader("ارفع الملف", type=["pdf", "docx", "txt", "png", "jpg", "jpeg"])

if uploaded_file is not None:
    st.write("تم رفع الملف:", uploaded_file.name)
    suffix = os.path.splitext(uploaded_file.name)[1]
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        tmp.write(uploaded_file.getvalue())
        tmp_path = tmp.name
    try:
        if uploaded_file.name.lower().endswith(".pdf"):
            text = read_pdf(tmp_path)
        else:
            text = read_file(tmp_path)
        st.success("تم قراءة الملف بنجاح")
        st.write(text[:500] + "...")
        action = st.radio("عايز تعمل ايه؟", ["تلخيص", "أسئلة مراجعة", "شرح كلمات صعبة"])
        if st.button("نفذ"):
            with st.spinner("جاري التنفيذ..."):
                try:
                    if action == "تلخيص":
                        result = summarize(text[:8000])
                    elif action == "أسئلة مراجعة":
                        result = make_questions(text[:8000])
                    elif action == "شرح كلمات صعبة":
                        result = explain_words(text[:8000])
                    st.write(result)
                except Exception as e:
                    st.error(f"حصل خطأ: {e}")
    except Exception as e:
        st.error(f"حصل خطأ في قراءة الملف: {e}")
