# src/c_functions/c2_functools.py
# functools 는 함수를 다루는 도구가 든 표준 라이브러리예요.
# (import 는 다음 시간 C-3 에서 자세히 — 지금은 "도구를 꺼내 쓴다" 정도)
from functools import reduce, partial

likes = [120, 8500, 320, 9200]

# reduce(함수, 리스트) = 옆으로 누적해서 하나로 줄이기
total = reduce(lambda acc, x: acc + x, likes)
print(total)        # 18140
print(sum(likes))   # 18140  ← 같은 결과, 사실 sum() 이 더 읽기 쉬워요

# 최댓값을 누적으로 구하기 (이것도 max() 가 더 명확)
biggest = reduce(lambda acc, x: acc if acc > x else x, likes)
print(biggest)      # 9200


# partial = 함수의 일부 인자를 미리 고정한 새 함수
def power(base, exp):
    return base ** exp


square = partial(power, exp=2)
cube = partial(power, exp=3)
print(square(5))    # 25
print(cube(2))      # 8
