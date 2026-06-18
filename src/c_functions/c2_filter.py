# src/c_functions/c2_filter.py
# filter(함수, 반복가능한것) = 함수가 True 를 돌려주는 원소만 남김

likes = [120, 8500, 320, 9200, 80]

# 좋아요 1000 이상만 남기기 (인기 게시물)
popular = list(filter(lambda x: x >= 1000, likes))
print(popular)          # [8500, 9200]

# 빈 문자열이 아닌 캡션만 남기기
captions = ["첫 게시물", "", "여행 중", "", "맛집 탐방"]
non_empty = list(filter(lambda c: c != "", captions))
print(non_empty)        # ['첫 게시물', '여행 중', '맛집 탐방']

# 컴프리헨션 필터로도 같은 일 (지난 시간 B-3)
popular_comp = [x for x in likes if x >= 1000]
print(popular_comp)     # [8500, 9200]
