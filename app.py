import streamlit as st

st.title("これは sample2.py のアプリです")
name = st.text_input("お名前は？")
if st.button("挨拶する"):
    st.success(f"こんにちは、{name} さん！")