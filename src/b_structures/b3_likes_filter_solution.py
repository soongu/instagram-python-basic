# src/b_structures/b3_likes_filter_solution.py
# [기초] 좋아요 다루기 — 컴프리헨션으로 변환·필터·라벨
likes = [120, 8500, 320, 1500, 90, 12000]

# 1) 모두 1씩 증가시킨 새 리스트
plus_one = [like + 1 for like in likes]
print("좋아요 +1:", plus_one)

# 2) 1000 넘는 인기글만 골라내기
popular = [like for like in likes if like > 1000]
print("인기글 좋아요:", popular)

# 3) 등급 라벨 붙이기 (삼항)
labels = ["인기" if like > 1000 else "일반" for like in likes]
print("등급:", labels)

# 4) 인기글이 몇 개인지
print("인기글 개수:", len(popular))
