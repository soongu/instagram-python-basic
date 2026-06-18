# src/c_functions/c2_caption_transform_solution.py
# [기초] map 과 람다로 캡션 다듬기

captions = ["  첫 게시물  ", "여행 중", "  맛집 탐방"]

# 1) 앞뒤 공백 제거 (strip) — map + 람다
trimmed = list(map(lambda c: c.strip(), captions))
print(trimmed)      # ['첫 게시물', '여행 중', '맛집 탐방']

# 2) 각 캡션 뒤에 해시태그 붙이기
tagged = list(map(lambda c: c.strip() + " #인스타", captions))
print(tagged)
# ['첫 게시물 #인스타', '여행 중 #인스타', '맛집 탐방 #인스타']

# 3) 다듬은 캡션의 글자 수 세기
lengths = list(map(lambda c: len(c.strip()), captions))
print(lengths)      # [5, 4, 5]
