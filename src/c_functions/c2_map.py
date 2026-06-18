# src/c_functions/c2_map.py
# map(함수, 반복가능한것) = 각 원소에 함수를 하나씩 적용한 결과

likes = [120, 8500, 320, 9200]

# 각 좋아요에 10을 곱하기 (이벤트 보너스!)
bonus = list(map(lambda x: x * 10, likes))
print(bonus)        # [1200, 85000, 3200, 92000]

# 각 단어를 해시태그로
words = ["일상", "여행", "맛집"]
tags = list(map(lambda w: "#" + w, words))
print(tags)         # ['#일상', '#여행', '#맛집']

# map 은 게으른 객체라 list() 로 감싸야 보여요
lazy = map(lambda x: x * 10, likes)
print(lazy)         # <map object at 0x...> (주소는 매번 달라요)
print(list(lazy))   # [1200, 85000, 3200, 92000]
print(list(lazy))   # []  ← 한 번 꺼내면 비어요 (B-3 제너레이터처럼)

# 컴프리헨션으로도 같은 일을 해요 (지난 시간 B-3)
tags_comp = ["#" + w for w in words]
print(tags_comp)    # ['#일상', '#여행', '#맛집']
