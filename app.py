import streamlit as st

st.title("المشروع بتاعنا")
st.write("جرب البرنامج هنا")

# هنا هنحط الكود بتاعك
# من الملفات التمانية

uploaded_file = st.file_uploader("ارفع ملف", type=["txt", "pdf"])

if uploaded_file is not None:
    st.write("الملف اترفع")
    st.write(uploaded_file.name)
