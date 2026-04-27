import streamlit as st
import quiz.Q_baseball as q_baseball


st.set_page_config(
    page_title="야구박사",
    layout="centered",
)

@st.cache_data
def load_baseball_quiz():
    return q_baseball.baseball_quiz()

baseball_quiz = load_baseball_quiz()


# 로그인 확인
if not st.session_state.get("login", False):
    st.warning("로그인이 필요합니다.")
    st.switch_page("pages/login.py")
    st.stop()

# 문제 풀었는 지 확인
if "baseball_answers" not in st.session_state:
    st.warning("아직 문제를 풀지 않았습니다.")
    st.switch_page("pages/baseball.py")
    st.stop()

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
        
st.markdown("<h1 style='text-align: center;'>결과 보기</h1>", unsafe_allow_html=True)

st.write("")
st.write("")

answers = st.session_state.baseball_answers
total = len(baseball_quiz)

# 점수 계산
score = 0
for i, q in enumerate(baseball_quiz):
    user_answer = answers.get(i)
    correct_answer = q["answer"]
    if user_answer == correct_answer:
        score += 1
total = len(baseball_quiz)
final_score = int((score / total) * 100) 

# 시간 계산
start_time = st.session_state.baseball_time
end_time = st.session_state.baseball_end_time

if start_time and end_time:
    elapsed_time = int(end_time - start_time)
else:
    elapsed_time = 0

minutes = elapsed_time // 60
seconds = elapsed_time % 60

# 총점 및 걸린시간
col1, col2 = st.columns(2)
with col1:
    st.header("총점")
    st.write(f"{final_score}점")
with col2:
    st.header("걸린 시간")
    st.write(f"{minutes}분 {seconds}초")

st.divider()

# 문제 결과
for i, q in enumerate(baseball_quiz):
    user_answer = answers.get(i, "답안 없음")
    correct_answer = q["answer"]
    is_correct = user_answer == correct_answer

    if is_correct:
        st.success(f"Q{i + 1}: 정답입니다!")
    else:
        st.error(f"Q{i + 1}: 오답입니다!")

    st.markdown(f"### Q{i+1}. {q['question']}")
    st.write("보기")

    for option in q["options"]:
        if option == correct_answer:
            st.markdown(f"<span style='color: green; font-weight: bold;'>{option}</span>",
                            unsafe_allow_html=True)
        elif option == user_answer:
            st.markdown(f"<span style='color: red; text-decoration: line-through;'>{option}(내 답변)</span>",
                            unsafe_allow_html=True)
        else:
            st.markdown(option)
    
    st.write(f"내 답변: {user_answer}")
    st.write(f"정답: {correct_answer}")

    if "explanation" in q:
        st.write(f"해설: {q['explanation']}")
    
    st.divider()








