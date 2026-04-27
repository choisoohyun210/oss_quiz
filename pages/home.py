import streamlit as st

st.set_page_config(
    page_title="야구박사",  
    layout="centered",
    initial_sidebar_state="expanded")

css = """
<style>

.stButton > button {
    width: 100%;
    height: 200px;
    font-size: 20px;
    border-radius: 10px;
    background-color: #EAEAEA;
    color: black;
    border: none;
    }

.stButton > button:hover {
    background-color: #FFBB00;
}
</style>
"""
st.markdown(css, unsafe_allow_html=True)

if st.button("시작하기",use_container_width=True):
    st.switch_page("pages/baseball.py")




