import streamlit as st

st.set_page_config(
    page_title="2022204041 최수현 과제",
    layout="centered",

)

st.title("2022204041 최수현 과제")

st.write("학번: 2022204041")
st.write("이름: 최수현")

if st.button("시작하기"):
    st.switch_page("pages/login.py")

