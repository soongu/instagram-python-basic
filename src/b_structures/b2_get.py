# src/b_structures/b2_get.py
# get() — 없는 이름표를 불러도 에러 대신 안전하게

profile = {"name": "jaehoon", "followers": 8500}

# get 은 없는 key 면 None 을 돌려준다 (에러 안 남)
print(profile.get("name"))      # jaehoon
print(profile.get("age"))       # None

# 기본값을 정해줄 수도 있다 — 없으면 이걸 대신 돌려준다
print(profile.get("age", 0))            # 0
print(profile.get("bio", "소개 없음"))    # 소개 없음

# in — 이름표가 있는지 먼저 확인 (지난 시간 리스트의 in 과 같은 결)
print("name" in profile)        # True
print("age" in profile)         # False

# if 와 함께 — 있을 때만 꺼내기
if "followers" in profile:
    print(f"팔로워: {profile['followers']}명")
