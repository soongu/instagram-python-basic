# src/b_structures/b3_intro.py
# 지난 시간 방식: for 로 또박또박 새 리스트 만들기
likes = [120, 8500, 320, 1500, 90]

plus_one = []
for like in likes:
    plus_one.append(like + 1)
print("for 로 만든 결과:", plus_one)

# 오늘 방식: 컴프리헨션으로 한 줄에 만들기
plus_one2 = [like + 1 for like in likes]
print("컴프리헨션 결과:", plus_one2)

# 문자열도 변환 — 이름을 모두 대문자로
names = ["jaehoon", "minji", "seungwoo"]
upper_names = [name.upper() for name in names]
print("대문자 이름:", upper_names)

# 글자 하나하나 떼어내기 ([글자 for 글자 in 단어])
letters = [ch for ch in "insta"]
print("글자 분해:", letters)
