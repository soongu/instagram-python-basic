# src/b_structures/b2_member_book_solution.py
# [응용] 회원 명부 훑기

members = [
    {"name": "jaehoon", "followers": 8500},
    {"name": "minji", "followers": 12000},
    {"name": "seungwoo", "followers": 320},
]

# 1) 한 명씩 출력
for member in members:
    print(f"{member['name']}: 팔로워 {member['followers']}명")

# 2) 팔로워가 가장 많은 사람 찾기 (첫 사람을 임시 1등으로 두고 비교)
top_name = members[0]["name"]
top_followers = members[0]["followers"]
for member in members:
    if member["followers"] > top_followers:
        top_followers = member["followers"]
        top_name = member["name"]
print(f"팔로워 최다: {top_name} ({top_followers}명)")

# 3) 팔로워 1000명 넘는 인기 회원 세기
popular = 0
for member in members:
    if member["followers"] >= 1000:
        popular = popular + 1
print(f"인기 회원: {popular}명")
