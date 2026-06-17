# src/a_intro/a2_fstring.py
# A-2: 연산과 문자열 (Step 5) — f-string 제대로 파헤치기
# 지난 시간 인사말에 쓴 f"..." 의 정체를 알아봅니다.

username = "minji"
likes = 1240
comments = 86

# 1) f 와 {} — 중괄호 안의 변수가 값으로 바뀐다
print(f"@{username} 님의 게시물")

# 2) 중괄호 안에는 '식'도 넣을 수 있다 (계산 결과가 들어감)
print(f"좋아요 + 댓글 = {likes + comments}")
print(f"2의 10제곱 = {2 ** 10}")

# 3) 포맷 지정 — 큰 수에 천단위 콤마(:,)
big_likes = 1234567
print(f"누적 좋아요: {big_likes:,}")           # 1,234,567

# 4) 포맷 지정 — 소수점 자리수(:.2f)
rating = 4.5678
print(f"평점: {rating:.2f}")                  # 4.57

# 5) 멀티라인 f-string — 따옴표 세 개(""")로 여러 줄을 한 번에
card = f"""[게시물 카드]
작성자 : @{username}
좋아요 : {big_likes:,}
평점   : {rating:.2f}"""
print(card)
