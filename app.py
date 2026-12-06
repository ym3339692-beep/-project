import streamlit as st
from pypdf import PdfReader

st.title("smart study assistant")
st.write("[جرب البرنامج هنا")

uploaded_file = st.file_uploader("ارفع ملف", type=["pdf", "txt"])

if uploaded_file is not None:
    st.success("الملف اترفع")
    st.write(uploaded_file.name)

    text = ""
    if uploaded_file.name.endswith(".pdf"):
        reader = PdfReader(uploaded_file)
        for page in reader.pages:
            text += (page.extract_text() or "") + "\n"
    else:
        text = uploaded_file.read().decode("utf-8", errors="ignore")

    st.write("---")
    st.write("اسأل عن الملف")

    question = st.text_input("اكتب سؤالك هنا")

    if st.button("Send"):
        if question == "":
            st.write("اكتب سؤال الاول")
        else:
            st.write("سؤالك: " + question)
            if "اسمي" in question:
                st.write("انت اسمك يوسف")
            elif "عايش" in question or "فين" in question:
                st.write("انت عايش في مصر")
            elif "بحب" in question:
                st.write("انت بتحب البرمجة")
            else:
                st.write("الملف بيقول:")
                st.write(text[:500])
