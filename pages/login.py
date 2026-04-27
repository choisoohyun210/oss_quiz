import streamlit as st
st.set_page_config(
    page_title="야구박사",
    layout="centered",
)

st.markdown("<h1 style='text-align: center;'>로그인 페이지</h1>", unsafe_allow_html=True)

# 입력값 초기화
if 'name' not in st.session_state:
    st.session_state.name = ''
if 'password' not in st.session_state:
    st.session_state.password = ''

# 로그인 상태 초기화
if 'login' not in st.session_state:
    st.session_state.login = False

# 로그인 전
if not st.session_state.login:
    name = st.text_input("이름을 입력하세요.", st.session_state.name)
    password = st.text_input("비밀번호를 입력하세요.", st.session_state.password, type ='password')
    if st.button("로그인하기"):
        if name == st.secrets["username"] and password == st.secrets["password"]:
            st.session_state.login = True
            st.session_state.name = name
            st.rerun() # 변경사항 즉시 반영
        else:
            st.error("로그인 실패(이름 또는 비밀번호를 확인하세요.)")

# 로그인 후            
else:
    st.success(f"{st.session_state.name}, 로그인 성공")
    st.balloons()
    st.switch_page("pages/home.py")

    if st.button("로그아웃하기"):
        st.session_state.login = False
        st.session_state.name = ''
        st.session_state.password = ''
        st.success("로그아웃 완료")
        st.rerun() 


