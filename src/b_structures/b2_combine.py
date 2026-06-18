# src/b_structures/b2_combine.py
# 그릇을 조합 — 딕셔너리(프로필) 여러 개를 리스트에 담는다

# 프로필 한 명 = 딕셔너리, 여러 명 = 딕셔너리들의 리스트
members = [
    {"name": "jaehoon", "followers": 8500},
    {"name": "minji", "followers": 12000},
    {"name": "seungwoo", "followers": 320},
]

# 리스트 번호로 한 명 고르고, 그 안에서 이름표로 꺼내기
print(members[0]["name"])       # jaehoon
print(members[1]["followers"])  # 12000

# 전체 훑기 — for 로 한 명씩, 안에서 이름표로 꺼내기
for member in members:
    name = member["name"]
    followers = member["followers"]
    print(f"{name}: 팔로워 {followers}명")

# 팔로워 1000명 넘는 사람만 세기
popular = 0
for member in members:
    if member["followers"] >= 1000:
        popular = popular + 1
print(f"인기 회원: {popular}명")
