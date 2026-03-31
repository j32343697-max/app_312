import streamlit as st

st.set_page_config(page_title="모임 회비 관리 계산기", layout="centered")

# Streamlit의 기본 요소를 완전히 제거하고 사진 디자인을 강제 이식
st.markdown("""
    <style>
    /* 1. 배경 및 전체 폰트 */
    .stApp { background-color: white !important; }
    h1 { text-align: center; color: #333 !important; font-weight: 800 !important; }
    .stCaption { text-align: center; color: #666 !important; margin-bottom: 2rem !important; }

    /* 2. 증감(+/—) 버튼 완전히 제거 및 깔끔한 테두리 */
    /* Streamlit 내부의 넘버 인풋용 버튼 스타일 제거 */
    button[data-testid="stNumberInputStepDown"], 
    button[data-testid="stNumberInputStepUp"] {
        display: none !important;
    }
    div[data-baseweb="input"] { 
        border: 1px solid #EAEAEA !important; 
        background-color: white !important;
        padding-right: 0px !important;
    }

    /* 3. 슬라이더: 이중 선 현상 제거 및 사진 속 하얀 버튼 구현 */
    .stSlider > div { padding: 0 !important; }
    /* 슬라이더 배경 (회색 선) */
    div[data-baseweb="slider"] { 
        height: 8px !important; 
        background: #EAEAEA !important; 
        border-radius: 4px !important; 
    }
    /* 슬라이더 진행바 (주황색 선) */
    div[data-baseweb="slider"] > div > div { 
        background: #FF7F27 !important; 
        height: 8px !important; 
        border-radius: 4px 0 0 4px !important;
    }
    /* 하얀색 조절 버튼 (주황 테두리) - 선 위에 정확히 안착 */
    div[role="slider"] { 
        width: 16px !important; 
        height: 16px !important; 
        background-color: white !important; 
        border: 2px solid #FF7F27 !important; 
        top: -4px !important; 
        box-shadow: none !important;
    }

    /* 4. 하단 버튼 (Submit 주황색 / Clear 회색) */
    .stButton > button {
        height: 3.5rem !important;
        border-radius: 8px !important;
        font-weight: bold !important;
        width: 100% !important;
        border: none !important;
    }
    /* Clear 버튼 */
    div[data-testid="column"]:nth-child(1) button { background-color: #ECECF1 !important; color: #333 !important; }
    /* Submit 버튼 */
    div[data-testid="column"]:nth-child(2) button { background-color: #FF7F27 !important; color: white !important; }

    /* 5. 결과창 배경색 고정 (비활성화 상태여도 흰색) */
    div[data-testid="stTextInput"] input:disabled {
        background-color: white !important;
        border: 1px solid #EAEAEA !important;
        color: #333 !important;
        opacity: 1 !important;
        -webkit-text-fill-color: #333 !important;
    }
    </style>
    """, unsafe_allow_html=True)

# 메인 레이아웃
st.title("모임 회비 관리 계산기")
st.caption("총 금액, 인원 수, 팁 비율을 입력하여 1인당 부담할 금액을 계산합니다.")

left_col, right_col = st.columns(2)

with left_col:
    # 증감 버튼이 사라진 깔끔한 입력창
    total = st.number_input("총 금액 (원)", value=100000)
    people = st.number_input("인원 수 (명)", value=4)
    
    # 팁 비율 레이블과 숫자칸/리셋버튼 배치
    t_header, t_input = st.columns([1.5, 1])
    with t_header:
        st.write("팁/서비스 비율 (%)")
    
    if 'tip' not in st.session_state: st.session_state.tip = 10
    
    with t_input:
        ts1, ts2 = st.columns([2, 1])
        with ts1:
            tip_n = st.number_input("tip_in", value=st.session_state.tip, label_visibility="collapsed")
        with ts2:
            # 사진 속 그 리셋 버튼 (↺)
            if st.button("↺"):
                st.session_state.tip = 10
                st.rerun()

    # 슬라이더 (이중 선 없음, 하얀 버튼 적용)
    tip_val = st.slider("sl", 0, 20, tip_n, label_visibility="collapsed")
    st.markdown("<div style='display:flex; justify-content:space-between; color:#CCC; font-size:12px; margin-top:-10px; padding:0 2px;'><span>0</span><span>20</span></div>", unsafe_allow_html=True)

# 계산
res_t = int(total * (1 + tip_val / 100))
res_p = int(res_t / people)

with right_col:
    st.text_input("1인당 금액 (원)", value=f"{res_p:,}", disabled=True)
    st.text_input("팁 포함 총 금액 (원)", value=f"{res_t:,}", disabled=True)

st.write("")

# 하단 버튼
b1, b2 = st.columns(2)
with b1:
    if st.button("Clear"):
        st.session_state.tip = 10
        st.rerun()
with b2:
    st.button("Submit")