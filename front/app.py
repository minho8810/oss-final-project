import streamlit as st
import requests

# 페이지 기본 설정 및 디자인
st.set_page_config(page_title="방학 여행 추천", page_icon="🏝️", layout="centered")

st.title("🏝️ 내 MBTI & 여행 취향 분석기")
st.subheader("나에게 딱 맞는 방학 여행 스타일은?")
st.write("아래 문항에 답변하고 결과를 확인해보세요!")

st.markdown("---")

# 예쁘게 구획 나누기 (Streamlit 레이아웃)
col1, col2 = st.columns(2)

with col1:
    mbti = st.radio(
        "🧠 나의 여행 성향은?",
        ["철저한 계획파 (J형)", "발길 닿는 대로 (P형)"],
        index=0
    )

with col2:
    vibe = st.radio(
        "🌆 선호하는 여행지 분위기는?",
        ["도시 야경과 쇼핑 (City)", "조용한 자연과 힐링 (Nature)"],
        index=0
    )

companion = st.selectbox(
    "👥 누구와 함께 떠나시나요?",
    ["나 홀로 유랑 (Solo)", "연인 및 친구 (Friend)", "가족 여행 (Family)"]
)

st.markdown("---")

# 추천 버튼 클릭 시 백엔드 API 호출
if st.button("🔥 내 맞춤 여행 스타일 분석하기", use_container_width=True):
    
    # 백엔드가 인식할 수 있도록 데이터 포맷팅
    payload = {
        "mbti_type": "J" if "J형" in mbti else "P",
        "vibe": "City" if "City" in vibe else "Nature",
        "companion": "Solo" if "Solo" in companion else ("Friend" if "Friend" in companion else "Family")
    }
    
    with st.spinner("백엔드 엔진에서 추천 스타일을 계산 중입니다..."):
        try:
            # 중요: docker-compose 환경이므로 서비스 이름인 'backend'로 접근
            response = requests.post("http://backend:8000/recommend", json=payload)
            
            if response.status_code == 200:
                result = response.json()
                
                # 결과 UI 꾸미기
                st.balloons()
                st.success(f"🎉 당신의 여행 스타일: **{result['style']}**")
                
                st.markdown("### 📍 추천 여행지")
                st.info(f"👉 **{result['destinations']}**")
                
                st.markdown("### 🏄 추천 액티비티")
                for act in result['activities']:
                    st.write(f"- {act}")
                    
                st.markdown("### 💡 여행 꿀팁")
                st.caption(result['tip'])
                
            else:
                st.error("백엔드 서버 응답 실패 (Status Code가 200이 아닙니다).")
        except Exception as e:
            st.error(f"백엔드 서버와 통신할 수 없습니다. 에러: {e}")