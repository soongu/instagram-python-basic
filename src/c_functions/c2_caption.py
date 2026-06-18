# src/c_functions/c2_caption.py
# 오늘 배운 람다·map·filter·sorted 를 한자리에서 써봐요.
# 인기 게시물만 골라(filter) → 좋아요 많은 순 정렬(sorted) → 한 줄 카드로 변환(map)

posts = [
    {"title": "노을", "likes": 120},
    {"title": "여행 사진", "likes": 8500},
    {"title": "맛집", "likes": 320},
    {"title": "오늘의 일상", "likes": 9200},
]

# 1) 좋아요 1000 이상만 (filter)
popular = list(filter(lambda p: p["likes"] >= 1000, posts))

# 2) 좋아요 많은 순 정렬 (sorted + key)
ranked = sorted(popular, key=lambda p: p["likes"], reverse=True)

# 3) 한 줄 카드로 변환 (map)
cards = list(map(lambda p: f'{p["title"]} (좋아요 {p["likes"]})', ranked))

for card in cards:
    print(card)
# 오늘의 일상 (좋아요 9200)
# 여행 사진 (좋아요 8500)
