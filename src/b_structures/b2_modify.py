# src/b_structures/b2_modify.py
# 딕셔너리는 가변 — 값을 더하고 고치고 뺄 수 있다

profile = {
    "name": "jaehoon",
    "followers": 8500,
    "posts": 42,
}

# 1) 값 수정 — 이름표에 새 값 대입
profile["followers"] = 9000
print(profile["followers"])     # 9000

# 2) 새 이름표 추가 — 없던 key 에 대입하면 새로 생긴다
profile["bio"] = "여행과 사진"
print(profile)                  # bio 가 추가됨

# 3) 삭제 — del
del profile["posts"]
print(profile)                  # posts 가 사라짐

# 4) pop — 빼면서 그 값을 돌려받는다
removed = profile.pop("bio")
print(removed)                  # 여행과 사진
print(profile)                  # bio 가 사라짐

# 몇 쌍 남았나?
print(len(profile))             # 2
