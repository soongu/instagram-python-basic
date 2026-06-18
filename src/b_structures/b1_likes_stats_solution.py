# src/b_structures/b1_likes_stats_solution.py
# [기초] 좋아요 통계 내기

likes = [8900, 320, 15000, 87, 1200]

count = len(likes)
total = sum(likes)
highest = max(likes)
lowest = min(likes)

# sorted() 는 정렬된 '새 리스트' — 원본은 그대로 둔다
ordered = sorted(likes)

print(f"게시물 {count}개 / 합계 {total} / 최고 {highest} / 최저 {lowest}")
print(f"원본 순서: {likes}")
print(f"정렬 결과: {ordered}")
