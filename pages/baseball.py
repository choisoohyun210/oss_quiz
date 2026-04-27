import streamlit as st
import quiz.Q_baseball as q_baseball
import time
from streamlit_autorefresh import st_autorefresh

st.set_page_config(
    page_title="야구박사",
    layout="centered")

@st.cache_data
def load_baseball_quiz():
    return q_baseball.baseball_quiz()

baseball_quiz = load_baseball_quiz()

# 로그인 확인
if not st.session_state.get("login", False):
    st.warning("로그인이 필요합니다.")
    st.switch_page("pages/login.py")
    st.stop()

if "baseball_curr" not in st.session_state:
    st.session_state.baseball_curr = 0

if "baseball_answers" not in st.session_state:
    st.session_state.baseball_answers = {}

if "baseball_time" not in st.session_state:
    st.session_state.baseball_time = time.time()

curr = st.session_state.baseball_curr
q = baseball_quiz[curr]
total = len(baseball_quiz)


# 로그아웃 버튼
L, R = st.columns([8, 2])
with R:
    if st.button("로그아웃하기"):
        st.session_state.login = False
        st.session_state.name = ''
        st.session_state.password = ''
        st.success("로그아웃 완료")
        st.switch_page("pages/login.py")
        st.rerun()

st_autorefresh(interval=1000, key="baseball_timer")
elapsed_time = int(time.time() - st.session_state.baseball_time)
minutes = elapsed_time // 60
seconds = elapsed_time % 60

with st.sidebar:
    st.header("진행 상황")
    st.write(f"답한 문제: {len(st.session_state.baseball_answers)} / {total}")
    st.write(f"경과 시간: {minutes}분 {seconds}초")

    st.divider()
    st.write("문제")

    for i in range(total):
        answer = st.session_state.baseball_answers.get(i, "답안 없음")

        if st.button(f"Q{i + 1}: {answer}", key=f"move_baseball_{i}"):
            st.session_state.baseball_curr = i
            st.rerun()


# 문제 화면
st.markdown("<h1 style='text-align: center;'>야구 문제 페이지</h1>", unsafe_allow_html=True)

st.write("")
st.write("")

st.subheader(f"Q{curr + 1}. {q['question']}")

# 문제
prev_answer = st.session_state.baseball_answers.get(curr)

selected_option = st.radio( "정답 선택하기",
                        q["options"], 
                        index=q["options"].index(prev_answer) if prev_answer in q["options"] else None,
                        key=f"baseball_option_{curr}")

if selected_option:
    st.session_state.baseball_answers[curr] = selected_option

st.divider()

col1, col2, col3 = st.columns(3)
with col1:
    if curr > 0:
        if st.button("이전 문제"):
        
            st.session_state.baseball_curr -= 1
            st.rerun()
    else:
        st.button("첫 번째 문제", disabled=True)

with col2:
    if curr < total - 1:
        if st.button("다음 문제"):
            st.session_state.baseball_curr += 1
            st.rerun()
    else:
        st.button("마지막 문제", disabled=True)

with col3:
    if st.button("제출하기"):
        if len(st.session_state.baseball_answers) < total:
            st.error("모든 문제에 답변해주세요.")
        else:
            st.session_state.baseball_end_time = time.time() 
            st.switch_page("pages/score.py")

