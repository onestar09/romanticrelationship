import streamlit as st
import hashlib
import random

# 페이지 설정
st.set_page_config(
    page_title="💘 연애 궁합 테스터 💘",
    page_icon="💕",
    layout="centered"
)

# 커스텀 CSS
st.markdown("""
<style>
    .main-title {
        text-align: center;
        font-size: 3em;
        background: linear-gradient(90deg, #FF6B9D, #FF8FAB, #FFC2D1, #FFB3C6);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: bold;
        padding: 20px;
    }
    .sub-title {
        text-align: center;
        color: #888;
        font-size: 1.2em;
        margin-bottom: 30px;
    }
    .love-card {
        background: linear-gradient(135deg, #FFE0EC, #FFC2D1);
        border-radius: 25px;
        padding: 30px;
        text-align: center;
        box-shadow: 0 10px 20px rgba(255,107,157,0.2);
        margin: 20px 0;
        border: 3px solid #FF6B9D;
    }
    .result-card {
        background: white;
        border-radius: 20px;
        padding: 25px;
        margin: 15px 0;
        box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        border-left: 5px solid #FF6B9D;
    }
    .stButton button {
        background: linear-gradient(90deg, #FF6B9D, #FF8FAB);
        color: white;
        font-size: 1.3em;
        font-weight: bold;
        border: none;
        border-radius: 30px;
        padding: 15px 40px;
        width: 100%;
        box-shadow: 0 5px 15px rgba(255,107,157,0.3);
    }
    .stButton button:hover {
        transform: scale(1.05);
        transition: 0.3s;
        box-shadow: 0 8px 20px rgba(255,107,157,0.5);
    }
    .heart-emoji {
        font-size: 4em;
        animation: pulse 1.5s infinite;
    }
    @keyframes pulse {
        0% { transform: scale(1); }
        50% { transform: scale(1.2); }
        100% { transform: scale(1); }
    }
</style>
""", unsafe_allow_html=True)

# 타이틀
st.markdown('<h1 class="main-title">💘 연애 궁합 테스터 💘</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-title">두 사람의 운명적 케미를 알려드려요! ✨</p>', unsafe_allow_html=True)

st.markdown("---")

# 이름 입력
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 💝 내 이름")
    my_name = st.text_input("내 이름", placeholder="예: 김철수", label_visibility="collapsed")

with col2:
    st.markdown("### 💖 상대방 이름")
    your_name = st.text_input("상대방 이름", placeholder="예: 이영희", label_visibility="collapsed")

# 추가 정보 (선택)
with st.expander("✨ 더 정확한 분석을 위한 추가 정보 (선택)"):
    col3, col4 = st.columns(2)
    with col3:
        my_birth = st.selectbox("내 띠", 
            ["선택안함", "🐭쥐", "🐮소", "🐯호랑이", "🐰토끼", "🐲용", "🐍뱀", 
             "🐴말", "🐑양", "🐵원숭이", "🐔닭", "🐶개", "🐷돼지"])
    with col4:
        your_birth = st.selectbox("상대방 띠", 
            ["선택안함", "🐭쥐", "🐮소", "🐯호랑이", "🐰토끼", "🐲용", "🐍뱀", 
             "🐴말", "🐑양", "🐵원숭이", "🐔닭", "🐶개", "🐷돼지"])

st.markdown("---")

# 궁합 계산 함수 (이름 기반 해시로 일관된 결과)
def calculate_love(name1, name2, birth1, birth2):
    # 이름 순서 상관없이 같은 결과가 나오도록 정렬
    combined = "".join(sorted([name1.strip(), name2.strip()]))
    combined += birth1 + birth2
    
    # 해시값으로 일관된 확률 생성
    hash_val = int(hashlib.md5(combined.encode()).hexdigest(), 16)
    
    love_percent = (hash_val % 51) + 50  # 50~100%
    friendship = (hash_val // 100 % 41) + 60  # 60~100%
    chemistry = (hash_val // 10000 % 51) + 50  # 50~100%
    communication = (hash_val // 1000000 % 41) + 60  # 60~100%
    
    return love_percent, friendship, chemistry, communication, hash_val

# 케미 타입 분석
def get_chemistry_type(score):
    if score >= 95:
        return "💎 운명의 짝", "하늘이 맺어준 인연이에요! 평생 함께할 운명!"
    elif score >= 85:
        return "🌟 환상의 커플", "너무 잘 어울려요! 보는 사람마다 부러워할 거예요!"
    elif score >= 75:
        return "💕 달콤한 연인", "달콤하고 행복한 연애가 가능한 사이!"
    elif score >= 65:
        return "🌸 풋풋한 사이", "서로 노력하면 예쁜 사랑이 피어날 거예요!"
    elif score >= 55:
        return "🌱 새싹 커플", "천천히 알아가면 좋은 관계가 될 수 있어요!"
    else:
        return "🤝 좋은 친구", "연인보다는 좋은 친구로 지내는 게 어울려요!"

# 조합 설명 생성
def get_combination_story(score, name1, name2):
    if score >= 90:
        stories = [
            f"{name1}님과 {name2}님은 마치 영화 속 주인공 같아요! 🎬",
            f"{name1}님의 매력과 {name2}님의 사랑스러움이 완벽하게 어우러져요! 💫",
            f"두 분은 첫눈에 반할 운명적 만남의 주인공이에요! ✨",
        ]
    elif score >= 75:
        stories = [
            f"{name1}님과 {name2}님은 서로를 빛나게 해주는 사이예요! 🌟",
            f"함께 있을 때 가장 행복한 모습이 될 두 분! 💕",
            f"서로의 장점을 잘 알아봐주는 멋진 커플이에요! 🎀",
        ]
    elif score >= 60:
        stories = [
            f"{name1}님과 {name2}님은 서로 배울 점이 많은 사이! 📚",
            f"천천히 알아가다 보면 진심이 통할 거예요! 🌸",
            f"노력과 이해로 더 깊어질 수 있는 관계예요! 💝",
        ]
    else:
        stories = [
            f"{name1}님과 {name2}님은 친구로서 더 빛나는 사이! 🤗",
            f"서로 다른 매력으로 좋은 친구가 될 수 있어요! 🌈",
            f"연애보다는 우정이 더 잘 어울리는 조합이에요! 🍀",
        ]
    return random.choice(stories)

# 데이트 추천
def get_date_recommendation(score):
    high = ["🎢 놀이공원에서 짜릿한 추억 만들기", "🌅 일출 보러 가기", 
            "🎬 로맨틱 영화 보기", "🍰 디저트 카페 투어", "🎆 야경 보러 가기"]
    mid = ["☕ 분위기 좋은 카페 가기", "🚶 한강 산책하기", 
           "🍿 영화관 데이트", "🍕 맛집 탐방", "📚 서점 데이트"]
    low = ["🎮 같이 게임하기", "🍔 편하게 밥 먹기", 
           "🏃 운동 같이 하기", "📺 넷플릭스 같이 보기", "🎲 보드게임 하기"]
    
    if score >= 80:
        return random.sample(high, 3)
    elif score >= 60:
        return random.sample(mid, 3)
    else:
        return random.sample(low, 3)

# 조언
def get_advice(score):
    if score >= 85:
        return "💌 망설이지 말고 마음을 표현해보세요! 좋은 결과가 있을 거예요!"
    elif score >= 70:
        return "💝 진심 어린 관심과 배려가 사랑을 키울 거예요!"
    elif score >= 55:
        return "🌱 서두르지 말고 천천히 친해져보세요. 좋은 인연이 될 수 있어요!"
    else:
        return "🌟 좋은 친구로 시작해보는 건 어떨까요? 우정도 소중한 인연이에요!"

# 결과 보기 버튼
if st.button("💘 우리의 궁합 알아보기! 💘"):
    if not my_name.strip() or not your_name.strip():
        st.error("⚠️ 두 사람의 이름을 모두 입력해주세요!")
    elif my_name.strip() == your_name.strip():
        st.warning("😅 같은 이름이에요! 다른 이름을 입력해주세요!")
    else:
        love, friend, chem, comm = calculate_love(
            my_name, your_name, my_birth, your_birth
        )[:4]
        
        # 효과
        if love >= 80:
            st.balloons()
        elif love >= 60:
            st.snow()
        
        # 메인 결과 카드
        st.markdown(f"""
        <div class="love-card">
            <div class="heart-emoji">💘</div>
            <h2 style="color: #FF6B9D;">{my_name} 💕 {your_name}</h2>
            <h1 style="font-size: 4em; color: #FF1493; margin: 20px 0;">{love}%</h1>
        </div>
        """, unsafe_allow_html=True)
        
        # 케미 타입
        chem_type, chem_desc = get_chemistry_type(love)
        st.markdown(f"### {chem_type}")
        st.success(chem_desc)
        
        st.markdown("---")
        
        # 세부 지표
        st.markdown("### 📊 세부 케미 분석")
        
        col_a, col_b = st.columns(2)
        with col_a:
            st.markdown("#### 💕 연애 지수")
            st.progress(love)
            st.caption(f"{love}%")
            
            st.markdown("#### 💬 소통 지수")
            st.progress(comm)
            st.caption(f"{comm}%")
        
        with col_b:
            st.markdown("#### 🤝 우정 지수")
            st.progress(friend)
            st.caption(f"{friend}%")
            
            st.markdown("#### ✨ 케미 지수")
            st.progress(chem)
            st.caption(f"{chem}%")
        
        st.markdown("---")
        
        # 조합 스토리
        st.markdown("### 📖 두 사람의 이야기")
        story = get_combination_story(love, my_name, your_name)
        st.info(story)
        
        # 데이트 추천
        st.markdown("### 🎀 추천 데이트 코스")
        dates = get_date_recommendation(love)
        for i, date in enumerate(dates, 1):
            st.markdown(f"**{i}.** {date}")
        
        st.markdown("---")
        
        # 최종 조언
        st.markdown("### 💌 큐피드의 조언")
        advice = get_advice(love)
        st.warning(advice)
        
        # 재미 요소
        st.markdown("---")
        st.markdown("### 🎯 특별 분석")
        
        col_x, col_y, col_z = st.columns(3)
        with col_x:
            st.metric("💖 매력 포인트", f"{(love + chem) // 2}점", "💕")
        with col_y:
            st.metric("🌟 미래 가능성", f"{(love + comm) // 2}점", "✨")
        with col_z:
            st.metric("🎁 행복 지수", f"{(love + friend) // 2}점", "🎉")
        
        st.markdown("---")
        st.caption("💡 이 결과는 재미로만 봐주세요! 진짜 사랑은 서로의 마음에 달려있어요 💕")

st.markdown("---")
st.markdown(
    '<p style="text-align:center; color:#999;">Made by 한별 | Powered by Streamlit</p>',
    unsafe_allow_html=True
)
