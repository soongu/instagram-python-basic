# src/a_intro/a2_hashtags.py
# A-2: 연산과 문자열 (Step 8) — split / join 으로 해시태그 다루기

caption = "오늘 카페 다녀왔어요 #일상 #카페 #감성"

# split() — 공백을 기준으로 글자를 '여러 조각'으로 자른다
parts = caption.split()
print(f"split 결과: {parts}")
print(f"조각 개수: {len(parts)}")
print(f"첫 조각 [0]: {parts[0]}")          # 오늘  (Step 6 의 [0] 그대로!)

# 구분자를 직접 정할 수도 있다 — 콤마로 자르기
profile_line = "민지,서울,사진작가"
fields = profile_line.split(",")
print(f"콤마로 자른 결과: {fields}")

# join() — 조각들을 하나의 글자로 다시 합친다 (자르기의 반대)
rejoined = " / ".join(parts)
print(f"join 으로 합치기: {rejoined}")

# 종합 — split 으로 자르고 join 으로 합쳐 들쭉날쭉한 띄어쓰기를 정리
messy = "  #Seoul   #Cafe   #Daily  "
clean = " ".join(messy.split())
print(f"정리 전: '{messy}'")
print(f"정리 후: '{clean}'")               # #Seoul #Cafe #Daily
