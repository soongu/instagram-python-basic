# src/b_structures/b2_iterate.py
# 딕셔너리 통째로 훑기 — keys / values / items

profile = {
    "name": "jaehoon",
    "followers": 8500,
    "posts": 42,
}

# keys() — 이름표만 모아서
print(profile.keys())       # dict_keys(['name', 'followers', 'posts'])

# values() — 값만 모아서
print(profile.values())     # dict_values(['jaehoon', 8500, 42])

# items() — (이름표, 값) 짝으로
print(profile.items())

# 그냥 for 는 이름표(key)를 돈다
for key in profile:
    print(key)              # name / followers / posts

# items() + 튜플 언패킹 — 이름표와 값을 한 번에
# (지난 시간 lat, lng = ... 처럼 짝을 한 번에 푼다)
for key, value in profile.items():
    print(f"{key}: {value}")
