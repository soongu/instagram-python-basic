# src/b_structures/b2_set_create.py
# 집합(set): 중복 없는 모음 — 순서도 없다

# 좋아요 누른 사람 목록에 중복이 있다면?
likers = ["minji", "jaehoon", "minji", "seungwoo", "jaehoon"]
print(len(likers))              # 5 — 중복 포함

# set 으로 만들면 중복이 사라진다
unique_likers = set(likers)
print(unique_likers)            # 중복 없는 모음 (순서는 보장 안 됨)
print(len(unique_likers))       # 3 — minji, jaehoon, seungwoo

# 다시 리스트로 — 중복 제거된 리스트
unique_list = list(set(likers))
print(len(unique_list))         # 3

# 집합 직접 만들기 — 중괄호 {}
tags = {"여행", "맛집", "여행", "일상"}
print(len(tags))                # 3 — '여행' 은 한 번만 (중복 자동 제거)

# 주의! 빈 중괄호 {} 는 딕셔너리다. 빈 집합은 set()
empty_set = set()
print(type(empty_set))          # <class 'set'>
print(type({}))                 # <class 'dict'>
