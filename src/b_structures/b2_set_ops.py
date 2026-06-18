# src/b_structures/b2_set_ops.py
# 집합 연산 — 맞팔은 교집합!

# 내가 팔로우하는 사람들
i_follow = {"minji", "seungwoo", "yuna", "dohyun"}
# 나를 팔로우하는 사람들
follows_me = {"minji", "yuna", "jisoo"}

# 교집합 & — 내가 팔로우 + 그쪽도 나를 팔로우 = 맞팔!
mutual = i_follow & follows_me
print(mutual)                   # minji, yuna (순서는 보장 안 됨)

# 합집합 | — 둘 중 하나라도 (나와 연결된 모든 사람, 중복 없이)
connected = i_follow | follows_me
print(len(connected))           # 5

# 차집합 - — 나는 팔로우하는데 그쪽은 날 안 함 (외사랑)
one_way = i_follow - follows_me
print(one_way)                  # seungwoo, dohyun (순서는 보장 안 됨)

# 부분집합 <= — 이 모임이 저 모임에 통째로 들어가나?
besties = {"minji", "yuna"}
print(besties <= i_follow)      # True (둘 다 i_follow 안에 있음)
