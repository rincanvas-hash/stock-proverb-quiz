"""20問で学ぶ 株の格言クイズのStreamlitアプリ。"""

from html import escape

import streamlit as st

from proverb_data import PROVERB_DATA, validate_proverb_data


st.set_page_config(page_title="20問で学ぶ 株の格言クイズ", page_icon="🎴", layout="centered")
validate_proverb_data()

st.markdown(
    """
<style>
.stApp {
  background-color: #F8F1E3;
  background-image: repeating-linear-gradient(45deg, rgba(36,59,90,.025) 0,
    rgba(36,59,90,.025) 1px, transparent 1px, transparent 18px),
    repeating-linear-gradient(-45deg, rgba(199,163,74,.02) 0,
    rgba(199,163,74,.02) 1px, transparent 1px, transparent 22px);
  color: #243B5A;
}
.block-container { max-width: 780px; padding-top: 4rem !important;
  padding-left: 1.25rem; padding-right: 1.25rem; padding-bottom: 3rem; }
header[data-testid="stHeader"] { background: transparent; }
h1, h2, h3, p, label, .stMarkdown { color: #243B5A; }
.main-title { font-size: clamp(2rem, 7vw, 3.1rem); line-height: 1.25;
  font-weight: 900; text-align: center; letter-spacing: .04em; margin: 0; }
.subtitle { text-align: center; font-size: clamp(1rem, 3.5vw, 1.25rem);
  margin: .8rem 0 1.5rem; }
.center-image { display: flex; justify-content: center; margin: .5rem auto 1.5rem; }
.center-image img { width: 100%; height: auto; object-fit: contain; }
.home-image img { max-width: 300px; } .question-image img { max-width: 150px; }
.result-image img { max-width: 220px; }
div[data-testid="stButton"] { width: 100%; margin-top: .5rem; margin-bottom: .75rem; }
div[data-testid="stButton"] > button { width: 100% !important; min-height: 64px;
  font-size: 1.15rem; font-weight: 800; border-radius: 16px; text-align: center;
  background: #C94F3D; color: white; border: 2px solid #C94F3D; }
div[data-testid="stButton"] > button:hover, div[data-testid="stButton"] > button:focus {
  background: #A83D2F; color: white; border-color: #A83D2F; }
.progress-label { font-size: 1.15rem; font-weight: 800; letter-spacing: .08em; }
.badge { display: inline-block; padding: .35rem .85rem; border: 1px solid #C7A34A;
  border-radius: 999px; color: #243B5A; background: #FFF8E8; font-weight: 700; }
.proverb-card { margin: 1rem 0; padding: 1.8rem 1rem; text-align: center;
  background: #FFFDF7; border: 1px solid #DCC88F; border-left: 6px solid #C7A34A;
  border-radius: 12px; box-shadow: 0 4px 14px rgba(36,59,90,.08);
  font-size: clamp(1.55rem, 5vw, 2.25rem); font-weight: 900; line-height: 1.45; }
.prompt { font-size: 1.15rem; font-weight: 800; margin: 1.3rem 0 .35rem; }
div[role="radiogroup"] label { background: #FFFDF7; border: 1px solid #DED2B9;
  border-radius: 10px; padding: .65rem .75rem; margin-bottom: .35rem; }
.feedback, .explain-card, .result-card, .notice { padding: 1rem 1.15rem; border-radius: 12px;
  margin: .8rem 0; line-height: 1.8; }
.correct { background: #EAF4E5; border-left: 5px solid #628A55; font-weight: 800; }
.incorrect { background: #FBE8E4; border-left: 5px solid #C94F3D; font-weight: 800; }
.explain-card { background: #FFFDF7; border: 1px solid #E4D8BE; }
.explain-card h3 { margin: 0 0 .4rem; font-size: 1.18rem; color: #C94F3D; }
.result-card { background: #FFFDF7; border: 2px solid #C7A34A; text-align: center; }
.score { font-size: clamp(2rem, 7vw, 3rem); font-weight: 900; color: #C94F3D; }
.title-rank { font-size: 1.5rem; font-weight: 900; }
.notice { margin-top: 1.5rem; background: rgba(255,253,247,.8); border-top: 2px solid #C7A34A;
  font-size: .9rem; }
div[data-testid="stProgress"] > div > div > div { background-color: #C94F3D; }
@media (max-width: 480px) { .block-container { padding-top: 4.5rem !important;
  padding-left: .9rem; padding-right: .9rem; padding-bottom: 2.5rem; } }
</style>
""",
    unsafe_allow_html=True,
)


DEFAULT_STATE = {
    "current_page": "home",
    "current_question": 0,
    "score": 0,
    "answered": False,
    "selected_answer": None,
    "quiz_finished": False,
}


def clear_radio_states():
    """残っている問題選択ウィジェットの状態を削除する。"""
    for key in list(st.session_state):
        if key.startswith("answer_radio_"):
            del st.session_state[key]


def reset_state(page="quiz"):
    """回答状態を初期化し、指定ページへ移動する。"""
    clear_radio_states()
    st.session_state.update(DEFAULT_STATE)
    st.session_state.current_page = page


for state_key, default_value in DEFAULT_STATE.items():
    if state_key not in st.session_state:
        st.session_state[state_key] = default_value


def image_block(path, css_class):
    """画像を加工せず、レスポンシブな中央配置で表示する。"""
    import base64

    with open(path, "rb") as image_file:
        encoded = base64.b64encode(image_file.read()).decode("ascii")
    st.markdown(
        f'<div class="center-image {css_class}"><img src="data:image/png;base64,{encoded}" alt=""></div>',
        unsafe_allow_html=True,
    )


def show_home():
    st.markdown('<h1 class="main-title">20問で学ぶ<br>株の格言クイズ</h1>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">昔から伝わる相場の知恵、あなたはいくつ知っている？</p>', unsafe_allow_html=True)
    image_block("proverb_quiz_home.png", "home-image")
    if st.button("格言クイズをはじめる", use_container_width=True):
        reset_state("quiz")
        st.rerun()


def show_quiz():
    index = st.session_state.current_question
    question = PROVERB_DATA[index]
    total = len(PROVERB_DATA)
    st.markdown(f'<div class="progress-label">第{index + 1}札 / {total}札</div>', unsafe_allow_html=True)
    st.progress((index + 1) / total)
    image_block("proverb_quiz_question.png", "question-image")
    st.markdown(f'<span class="badge">{escape(question["category"])}</span>', unsafe_allow_html=True)
    st.markdown(f'<div class="proverb-card">{escape(question["proverb"])}</div>', unsafe_allow_html=True)
    st.markdown('<div class="prompt">この格言が伝えていることは？</div>', unsafe_allow_html=True)
    radio_key = f'answer_radio_{question["id"]}'
    selected = st.radio(
        "選択肢",
        options=range(4),
        format_func=lambda choice: question["choices"][choice],
        index=None,
        key=radio_key,
        disabled=st.session_state.answered,
        label_visibility="collapsed",
    )

    if not st.session_state.answered:
        if st.button("回答する", use_container_width=True):
            if selected is None:
                st.warning("回答を1つ選んでください。")
            else:
                st.session_state.selected_answer = selected
                if selected == question["answer"]:
                    st.session_state.score += 1
                st.session_state.answered = True
                st.rerun()
        return

    is_correct = st.session_state.selected_answer == question["answer"]
    if is_correct:
        st.markdown('<div class="feedback correct">正解です！</div>', unsafe_allow_html=True)
    else:
        correct_choice = escape(question["choices"][question["answer"]])
        st.markdown(f'<div class="feedback incorrect">残念。正解は「{correct_choice}」です。</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="explain-card"><h3>格言の意味</h3>{escape(question["meaning"])}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="explain-card"><h3>今の投資に置き換えると</h3>{escape(question["modern_note"])}</div>', unsafe_allow_html=True)

    last_question = index == total - 1
    label = "結果を見る" if last_question else "次の格言へ"
    if st.button(label, use_container_width=True):
        del st.session_state[radio_key]
        if last_question:
            st.session_state.quiz_finished = True
            st.session_state.current_page = "result"
        else:
            st.session_state.current_question += 1
            st.session_state.answered = False
            st.session_state.selected_answer = None
        st.rerun()


def result_copy(score):
    if score >= 18:
        return "相場格言の達人", "昔から伝わる相場の知恵をよく理解しています！"
    if score >= 14:
        return "相場の知恵者", "すばらしい成績です。格言の意味が身についています。"
    if score >= 9:
        return "格言修業中", "あと少しです。気になった格言を振り返ってみましょう。"
    return "今日から格言見習い", "知らない格言に出会えたことが、最初の一歩です。"


def show_result():
    image_block("proverb_quiz_result.png", "result-image")
    st.markdown('<h1 class="main-title">株の格言クイズ 結果</h1>', unsafe_allow_html=True)
    score = st.session_state.score
    rank, message = result_copy(score)
    rate = score / len(PROVERB_DATA) * 100
    st.markdown(
        f'<div class="result-card"><div class="score">{score} / {len(PROVERB_DATA)}問 正解</div>'
        f'<p>正答率：<strong>{rate:.0f}％</strong></p><div class="title-rank">称号：{rank}</div><p>{message}</p></div>',
        unsafe_allow_html=True,
    )
    if st.button("もう一度挑戦する", use_container_width=True):
        reset_state("quiz")
        st.rerun()
    if st.button("トップページへ戻る", use_container_width=True):
        reset_state("home")
        st.rerun()
    st.markdown(
        """<div class="notice"><strong>内容確認日：2026年8月7日</strong><br><br>
相場格言は、過去の経験や投資家心理から生まれた考え方です。<br>
将来の値動きや利益を保証するものではありません。<br>
客観的な情報を確認したうえで、投資判断の参考としてご利用ください。<br>
このアプリは個別商品の推奨や投資助言を行うものではありません。<br><br>
<strong>主な参考：</strong><br>日本証券業協会「相場格言集」<br>野村證券「証券用語解説集」</div>""",
        unsafe_allow_html=True,
    )


if st.session_state.current_page == "quiz":
    show_quiz()
elif st.session_state.current_page == "result" and st.session_state.quiz_finished:
    show_result()
else:
    show_home()
