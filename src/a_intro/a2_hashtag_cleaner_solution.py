# src/a_intro/a2_hashtag_cleaner_solution.py
# [심화] 해시태그 정리기

raw = "  Coffee Time!!   #Seoul  #CAFE  #Daily  "

caption = raw.strip()                 # 1) 앞뒤 공백 제거
caption = caption.replace("!", "")    # 2) 느낌표 제거
caption = " ".join(caption.split())   # 3) 여러 칸 띄어쓰기를 한 칸으로
caption = caption.lower()             # 4) 영문을 소문자로 통일

print(f"정리 전: '{raw}'")
print(f"정리 후: '{caption}'")
