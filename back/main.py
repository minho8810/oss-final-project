from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# 프런트엔드에서 보낼 데이터 규격 정의
class TravelInput(BaseModel):
    mbti_type: str    # "J" 또는 "P"
    vibe: str         # "City" 또는 "Nature"
    companion: str    # "Solo", "Friend", "Family"

@app.post("/recommend")
def get_recommendation(data: TravelInput):
    # 1. J형 (계획파) 추천 로직
    if data.mbti_type == "J":
        if data.vibe == "City":
            style = "분 단위로 짜여진 완벽한 도심 스마트 투어"
            activities = ["유명 미술관 사전 예약 방문", "야경이 한눈에 보이는 루프탑 바", "트렌디한 팝업스토어 순례"]
            dest = "서울 성수/홍대, 도쿄 시부야"
        else:
            style = "일정표대로 움직이는 고즈넉한 힐링 투어"
            activities = ["아침 정원 산책 및 요가", "평점 높은 전통 찻집 투어", "예약제 숲길 도슨트 투어"]
            dest = "교토, 강원도 평창"

    # 2. P형 (즉흥파) 추천 로직
    else:
        if data.vibe == "City":
            style = "발길 닿는 대로 즐기는 시티 네온사인 방랑기"
            activities = ["목적지 없이 로컬 골목길 탐방", "길거리 버스킹 구경하기", "즉흥적으로 들어간 심야식당"]
            dest = "홍콩, 태국 방콕"
        else:
            style = "대책 없이 떠나는 대자연 속 야생 유랑"
            activities = ["날씨 보고 결정하는 스쿠터 드라이브", "일몰 명소에서 멍 때리기", "현지인 추천 계곡 찾아가기"]
            dest = "제주도, 인도네시아 발리"

    # 동행자 유형에 따른 추가 멘트 가공
    companion_tips = {
        "Solo": "혼자만의 온전한 자유를 만끽하며 나에게 집중하는 시간입니다.",
        "Friend": "친구/연인과 인생샷을 남기고 밤새 수다 떨기 좋은 구성입니다.",
        "Family": "가족 모두가 만족할 수 있는 편안한 동선과 인프라가 갖춰진 곳입니다."
    }
    
    return {
        "style": style,
        "activities": activities,
        "destinations": dest,
        "tip": companion_tips.get(data.companion, "")
    }