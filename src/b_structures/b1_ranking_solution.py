# src/b_structures/b1_ranking_solution.py
# [심화] 게시물 순위표 만들기

feed = [
    [8900, "여행 사진"],
    [320, "맛집 탐방"],
    [15000, "운동 기록"],
    [1200, "독서 노트"],
]

# 좋아요 많은 순으로 정렬 (각 칸의 첫 번째 = 좋아요 기준)
feed.sort(reverse=True)

rank = 1
for post in feed:
    likes = post[0]
    title = post[1]
    print(f"{rank}위: {title} (좋아요 {likes})")
    rank = rank + 1

# 인기글(1000 이상) 세기
popular_count = 0
for post in feed:
    if post[0] >= 1000:
        popular_count = popular_count + 1

print(f"인기글: {popular_count}개")
