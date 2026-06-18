# src/b_structures/b2_create.py
# 딕셔너리: 번호 대신 '이름표(key)' 로 값을 찾는 그릇

# 지난 시간 리스트는 번호(0, 1, 2)로 찾았다
profile_list = ["jaehoon", 8500, 42]
print(profile_list[1])          # 8500 — 근데 1번이 뭐였더라?

# 딕셔너리는 '이름표' 로 찾는다 — 사전에서 단어로 뜻 찾듯이
profile = {
    "name": "jaehoon",
    "followers": 8500,
    "posts": 42,
}
print(profile)
print(type(profile))            # <class 'dict'>

# 이름표(key)로 값(value) 꺼내기
print(profile["name"])          # jaehoon
print(profile["followers"])     # 8500

# 빈 딕셔너리로 시작할 수도 있다
empty = {}
print(empty)                    # {}
print(type(empty))              # <class 'dict'>

# 몇 쌍이 들어있나?
print(len(profile))             # 3
