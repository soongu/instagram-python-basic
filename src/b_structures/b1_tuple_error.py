# src/b_structures/b1_tuple_error.py
# 튜플은 불변 — 자리를 고치려 하면 에러가 난다 (에러는 친구!)

point = (1, 2)
point[0] = 99   # TypeError: 'tuple' object does not support item assignment
