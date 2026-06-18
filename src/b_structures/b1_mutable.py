# src/b_structures/b1_mutable.py
# 바뀌는 그릇(리스트)과 안 바뀌는 값(문자열)

# 리스트는 '가변(mutable)' — 만든 뒤에도 내용을 바꿀 수 있다
likes = [8900, 320]
likes.append(15000)
likes[0] = 9000
print(likes)            # [9000, 320, 15000]

# 문자열은 '불변(immutable)' — 한 글자도 직접 못 바꾼다
name = "jaehoon"
upper = name.upper()    # 바꾸는 게 아니라 '새 문자열' 을 돌려받는 것
print(name)             # jaehoon   (원본 그대로!)
print(upper)            # JAEHOON

# 함정: b = a 는 '같은 그릇' 에 이름표를 하나 더 붙이는 것!
a = [1, 2, 3]
b = a                   # 복사가 아니다! a 와 b 는 같은 리스트
b.append(4)
print(a)                # [1, 2, 3, 4]  ← a 도 같이 바뀜!
print(b)                # [1, 2, 3, 4]

# 진짜 복사하려면 — [:] 또는 .copy()
original = [1, 2, 3]
clone = original[:]     # 통째 슬라이싱 = 새 그릇
clone.append(99)
print(original)         # [1, 2, 3]   (안 바뀜!)
print(clone)            # [1, 2, 3, 99]

copy2 = original.copy() # .copy() 도 같은 효과
copy2.append(77)
print(original)         # [1, 2, 3]
print(copy2)            # [1, 2, 3, 77]
