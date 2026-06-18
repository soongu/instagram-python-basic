# src/a_intro/a3_banned_word_while_solution.py
# [생각해볼 주제 3] break 없이 while + 조건만으로 금지어 검사하기

tags = "오늘 카페 다녀왔어요 #일상 #광고 #감성".split()
found = False
i = 0

while i < len(tags) and not found:
    if tags[i] == "#광고":
        found = True
    i = i + 1

if found:
    print("광고가 포함된 게시물이에요!")
else:
    print("깨끗한 게시물이에요")
