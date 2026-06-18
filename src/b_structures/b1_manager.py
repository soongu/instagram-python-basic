# src/b_structures/b1_manager.py
# 종합 실습 — 게시물 목록 매니저
# (각 게시물 = [좋아요 수, 제목] 형태로 담는다)

feed = [
    [8900, "여행 사진"],
    [320, "맛집 탐방"],
    [15000, "운동 기록"],
]

# 1) 새 게시물 추가
feed.append([1200, "독서 노트"])
print(f"게시물 수: {len(feed)}개")

# 2) 좋아요 많은 순으로 정렬
#    각 칸이 [좋아요, 제목] 이라, 정렬하면 첫 칸(좋아요) 기준으로 줄을 선다
feed.sort(reverse=True)

# 3) 순위 출력
rank = 1
for post in feed:
    post_likes = post[0]
    title = post[1]
    print(f"{rank}위: {title} (좋아요 {post_likes})")
    rank = rank + 1

# 4) 통계 — 인기글(1000 이상) 세기 + 전체 좋아요 합
popular_count = 0
total_likes = 0
for post in feed:
    post_likes = post[0]
    total_likes = total_likes + post_likes
    if post_likes >= 1000:
        popular_count = popular_count + 1

print(f"인기글: {popular_count}개 / 전체 좋아요: {total_likes}")

# 5) 가장 인기 있는 게시물 (정렬했으니 맨 앞)
top = feed[0]
print(f"최고 인기글: {top[1]} (좋아요 {top[0]})")
