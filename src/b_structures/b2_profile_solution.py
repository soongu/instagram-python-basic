# src/b_structures/b2_profile_solution.py
# [기초] 내 프로필 딕셔너리 만들기

# 1) 프로필 딕셔너리 만들기
profile = {
    "name": "jaehoon",
    "followers": 8500,
    "posts": 42,
}

# 2) 이름 꺼내기 + 이름표 개수 세기
print(f"이름: {profile['name']}")
print(f"정보 항목 수: {len(profile)}개")

# 3) 팔로워 수 수정 + 소개글 추가
profile["followers"] = 9000
profile["bio"] = "여행과 사진을 기록합니다"
print(profile)

# 4) get 으로 안전하게 꺼내기
print(profile.get("bio", "소개 없음"))     # 소개글이 있으니 실제 값
print(profile.get("age", 0))             # age 이름표가 없으니 기본값 0
