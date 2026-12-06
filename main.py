import os
from html import escape

import streamlit as st
from langchain_openai import ChatOpenAI


st.set_page_config(
    page_title="AI Poet | 인공지능 시인",
    page_icon="✒️",
    layout="centered",
)

st.markdown(
    """
    <style>
    .stApp { background: linear-gradient(145deg, #111827 0%, #1d2540 52%, #382c4c 100%); }
    .block-container { max-width: 820px; padding-top: 3rem; padding-bottom: 4rem; }
    .hero { padding: 2rem 2.2rem; border: 1px solid #ffffff25; border-radius: 24px;
            background: #ffffff0c; margin-bottom: 1.2rem; }
    .hero-kicker { color: #d6b8ff; letter-spacing: .16em; text-transform: uppercase;
                   font-size: .78rem; font-weight: 700; }
    .hero h1 { color: #fff; margin: .5rem 0; font-size: 2.8rem; }
    .hero p { color: #d4d4e2; font-size: 1.05rem; margin-bottom: 0; }
    .poem-card { background: #fffaf2; color: #282238; padding: 2rem 2.2rem;
                 border-radius: 20px; line-height: 2; font-size: 1.08rem;
                 white-space: pre-wrap; border: 1px solid #f1e6d6; }
    .stButton > button { border-radius: 12px; font-weight: 700; min-height: 3rem; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <section class="hero">
      <div class="hero-kicker">A small poem, a new perspective</div>
      <h1>✒️ 인공지능 시인</h1>
      <p>오늘의 마음과 장면을 들려주세요. 당신만의 시를 써드릴게요.</p>
    </section>
    """,
    unsafe_allow_html=True,
)

with st.form("poem_form"):
    subject = st.text_input(
        "시의 주제",
        placeholder="예: 늦은 밤 창가에 내리는 비",
        max_chars=120,
    )
    col1, col2 = st.columns(2)
    with col1:
        mood = st.selectbox("시의 분위기", ["따뜻하고 다정하게", "고요하고 사색적으로", "밝고 경쾌하게", "쓸쓸하고 서정적으로", "자유롭게"])
    with col2:
        style = st.selectbox("시의 형식", ["자유시", "짧은 4연 시", "하이쿠풍의 짧은 시"])
    submitted = st.form_submit_button("시 한 편 쓰기  ✨", use_container_width=True)

if submitted:
    if not subject.strip():
        st.warning("시의 주제를 한 가지 적어주세요.")
    else:
        try:
            api_key = st.secrets["OPENAI_API_KEY"]
        except Exception:
            api_key = os.getenv("OPENAI_API_KEY", "")
        if not api_key:
            st.error("API 키가 설정되지 않았어요. 배포 환경의 Secrets에 OPENAI_API_KEY를 등록해주세요.")
        else:
            prompt = (
                "한국어 시를 쓰는 시인으로 답하세요. 아래 조건을 반영해 독창적인 시 한 편만 작성하세요.\n"
                f"주제: {subject.strip()}\n분위기: {mood}\n형식: {style}\n"
                "과장된 설명이나 해설은 붙이지 말고, 제목을 포함해 주세요."
            )
            try:
                with st.spinner("마음에 어울리는 말을 고르고 있어요…"):
                    result = ChatOpenAI(model="gpt-4o-mini", api_key=api_key, temperature=0.9).invoke(prompt)
                st.markdown("### 오늘의 시")
                st.markdown(f'<div class="poem-card">{escape(result.content)}</div>', unsafe_allow_html=True)
            except Exception:
                st.error("시를 만드는 중 문제가 생겼어요. API 키와 사용량 설정을 확인한 뒤 다시 시도해주세요.")

st.caption("AI가 만든 시는 영감을 위한 초안입니다. 마음에 드는 표현을 자유롭게 다듬어보세요.")
