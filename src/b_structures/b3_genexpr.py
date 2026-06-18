# src/b_structures/b3_genexpr.py
likes = [120, 8500, 320, 1500, 90]

# 리스트 컴프리헨션: 결과를 모두 메모리에 쌓은 뒤 합산
total_list = sum([like for like in likes])
print("리스트로 합계:", total_list)

# 제너레이터 표현식: 괄호 () — 하나씩 꺼내 쓴다 (메모리 절약)
total_gen = sum(like for like in likes)
print("제너레이터로 합계:", total_gen)

# 제너레이터는 한 번만 소진된다
gen = (like for like in likes)
print("제너레이터 객체:", gen)
print("처음 합계:", sum(gen))
print("두 번째 합계:", sum(gen))  # 이미 소진 → 0

# max 에도 바로 넣을 수 있다
print("가장 많은 좋아요:", max(like for like in likes))
