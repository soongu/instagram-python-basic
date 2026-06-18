# src/b_structures/b3_extractor.py
# 게시물 캡션들
captions = [
    "오늘 날씨 좋다 #일상 #날씨",
    "제주도 여행 #여행 #제주 #일상",
    "맛집 발견 #맛집 #여행",
]

# 1) 각 캡션을 단어로 쪼개 # 로 시작하는 것만 모으기 (split + 중첩 컴프리헨션 + 필터)
all_tags = [word for caption in captions for word in caption.split() if word.startswith("#")]
print("뽑아낸 해시태그 전체:", all_tags)

# 2) 중복 없는 해시태그 종류 (set 컴프리헨션 + # 떼기)
unique = {tag.replace("#", "") for tag in all_tags}
print("해시태그 종류:", unique)
print("종류 수:", len(unique))

# 3) 좋아요 필터 — 1000 넘는 인기글만
post_likes = [120, 8500, 320]
popular = [like for like in post_likes if like > 1000]
print("인기 게시물 좋아요:", popular)

# 4) 게시물 번호와 그 게시물의 태그를 함께 (enumerate)
for num, caption in enumerate(captions, start=1):
    tags_in_post = [w for w in caption.split() if w.startswith("#")]
    print(f"{num}번 게시물 태그: {tags_in_post}")
