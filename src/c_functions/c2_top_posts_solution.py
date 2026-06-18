# src/c_functions/c2_top_posts_solution.py
# [응용] filter 와 sorted(key=) 로 인기 게시물 순위 만들기

posts = [
    {"title": "노을", "likes": 120},
    {"title": "여행 사진", "likes": 8500},
    {"title": "맛집", "likes": 320},
    {"title": "오늘의 일상", "likes": 9200},
    {"title": "카페 투어", "likes": 1500},
]

# 1) 좋아요 1000 이상만 남기기
popular = list(filter(lambda p: p["likes"] >= 1000, posts))

# 2) 좋아요 많은 순으로 정렬
ranked = sorted(popular, key=lambda p: p["likes"], reverse=True)

# 3) 순위 매겨 출력 (enumerate — 지난 시간 B-3)
for rank, p in enumerate(ranked, start=1):
    print(f'{rank}위: {p["title"]} ({p["likes"]} 좋아요)')
# 1위: 오늘의 일상 (9200 좋아요)
# 2위: 여행 사진 (8500 좋아요)
# 3위: 카페 투어 (1500 좋아요)

# 가장 인기 있는 게시물 하나만 (max + key)
best = max(posts, key=lambda p: p["likes"])
print("최고 인기:", best["title"])   # 최고 인기: 오늘의 일상
