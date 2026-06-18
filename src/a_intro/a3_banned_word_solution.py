# src/a_intro/a3_banned_word_solution.py
# [응용] 캡션 금지어 검사기

caption = "오늘 카페 다녀왔어요 #일상 #광고 #감성"
banned = "#광고"

for tag in caption.split():
    if tag == banned:
        print("광고가 포함된 게시물이에요!")
        break
else:
    print("깨끗한 게시물이에요")
