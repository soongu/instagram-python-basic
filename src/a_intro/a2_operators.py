# src/a_intro/a2_operators.py
# A-2: 연산과 문자열 (Step 1~3) — 산술·비교·논리 연산자
# 이 파일은 위에서 아래로 순서대로 실행됩니다.

# =========================================================
# Step 1. 산술 연산자
# =========================================================

# 게시물 두 개의 좋아요 수
likes_post1 = 120
likes_post2 = 86

# 기본 사칙연산
total_likes = likes_post1 + likes_post2
diff_likes = likes_post1 - likes_post2
print(f"좋아요 합계: {total_likes}")
print(f"좋아요 차이: {diff_likes}")

# 곱하기
weekly_likes = total_likes * 7
print(f"한 주(7일) 예상 좋아요: {weekly_likes}")

# 나누기 두 가지 — / 는 항상 소수(float), // 는 몫만(정수)
post_count = 3
average_float = total_likes / post_count
average_floor = total_likes // post_count
print(f"게시물당 평균 좋아요(/): {average_float}")
print(f"게시물당 평균 좋아요(//, 몫만): {average_floor}")

# 나머지 % — 남는 좋아요가 몇 개인지
remainder = total_likes % post_count
print(f"평균을 나눈 뒤 남는 좋아요(%): {remainder}")

# 거듭제곱 ** — 2의 10제곱
power = 2 ** 10
print(f"2의 10제곱(**): {power}")

# =========================================================
# Step 2. 비교 연산자  (결과는 True / False)
# =========================================================

# = 는 "대입"(값을 담기), == 는 "비교"(같은지 묻기)
my_likes = 120
your_likes = 86

print(f"내 좋아요와 네 좋아요가 같은가(==): {my_likes == your_likes}")
print(f"내 좋아요와 네 좋아요가 다른가(!=): {my_likes != your_likes}")
print(f"내 좋아요가 더 큰가(>): {my_likes > your_likes}")
print(f"내 좋아요가 더 작은가(<): {my_likes < your_likes}")
print(f"내 좋아요가 120 이상인가(>=): {my_likes >= 120}")
print(f"네 좋아요가 100 이하인가(<=): {your_likes <= 100}")

# =========================================================
# Step 3. 논리 연산자  (and / or / not 으로 비교 결과를 묶기)
# =========================================================

# 인기 게시물 기준: 좋아요 100 이상 그리고(and) 댓글 10 이상
likes = 120
comments = 14

is_many_likes = likes >= 100
is_many_comments = comments >= 10
is_popular = is_many_likes and is_many_comments
print(f"좋아요 100 이상인가: {is_many_likes}")
print(f"댓글 10 이상인가: {is_many_comments}")
print(f"인기 게시물인가(and): {is_popular}")

# 둘 중 하나만 만족해도 추천: 좋아요 1000 이상 또는(or) 댓글 100 이상
is_viral = likes >= 1000 or comments >= 100
print(f"화제의 게시물인가(or): {is_viral}")

# not 으로 결과를 뒤집기 — 인기 게시물이 아닌가?
is_not_popular = not is_popular
print(f"인기 게시물이 아닌가(not): {is_not_popular}")
