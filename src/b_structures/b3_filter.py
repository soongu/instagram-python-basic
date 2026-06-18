# src/b_structures/b3_filter.py
likes = [120, 8500, 320, 1500, 90, 12000]

# 좋아요 1000 넘는 것만 골라내기 (if 필터)
popular = [like for like in likes if like > 1000]
print("인기 게시물 좋아요:", popular)

# 1~10 중 짝수만 골라내기
evens = [n for n in range(1, 11) if n % 2 == 0]
print("1~10 중 짝수:", evens)

# 삼항(조건식): 1000 넘으면 "인기", 아니면 "일반"
labels = ["인기" if like > 1000 else "일반" for like in likes]
print("등급 표시:", labels)
