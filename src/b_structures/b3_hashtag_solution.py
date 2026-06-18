# src/b_structures/b3_hashtag_solution.py
# [응용] 해시태그 추출기 — 중첩 컴프리헨션 + 필터 + set 중복 제거
captions = [
    "오늘 #일상 #브이로그",
    "여행 가자 #여행 #일상 #제주",
    "#맛집 탐방 #여행",
]

# 모든 캡션에서 해시태그만 추출 (바깥 for = 캡션, 안쪽 for = 단어)
tags = [word for caption in captions for word in caption.split() if word.startswith("#")]
print("전체 해시태그:", tags)
print("전체 개수:", len(tags))

# 중복 없는 종류 (set 컴프리헨션, # 떼기)
unique = {tag.replace("#", "") for tag in tags}
print("해시태그 종류:", unique)
print("종류 수:", len(unique))
