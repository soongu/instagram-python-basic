# src/c_functions/c2_sorted.py
# sorted(리스트, key=함수) = "무엇을 기준으로" 정렬할지 함수로 정해요.

posts = [
    {"title": "노을", "likes": 120},
    {"title": "여행 사진", "likes": 8500},
    {"title": "맛집", "likes": 320},
    {"title": "오늘의 일상", "likes": 9200},
]

# 좋아요 적은 순 (오름차순 기본)
by_likes = sorted(posts, key=lambda p: p["likes"])
print(by_likes[0]["title"])     # 노을
print(by_likes[-1]["title"])    # 오늘의 일상

# 좋아요 많은 순 (reverse=True) — 지난 시간 예고했던 "좋아요순 정렬"!
top = sorted(posts, key=lambda p: p["likes"], reverse=True)
for p in top:
    print(p["title"], p["likes"])
# 오늘의 일상 9200
# 여행 사진 8500
# 맛집 320
# 노을 120

# 제목 길이 순으로도 정렬 가능 (같은 길이는 원래 순서 유지 = 안정 정렬)
by_len = sorted(posts, key=lambda p: len(p["title"]))
print([p["title"] for p in by_len])
# ['노을', '맛집', '여행 사진', '오늘의 일상']

# max / min 도 key= 를 받아요
most = max(posts, key=lambda p: p["likes"])
print(most["title"])            # 오늘의 일상
