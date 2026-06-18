# src/b_structures/b1_tuple.py
# 튜플: 묶어서 한 번에, 그리고 못 바꾼다

# 좌표처럼 '한 쌍' 으로 묶여 의미 있는 값 — 튜플 (소괄호)
location = (37.5, 127.0)        # (위도, 경도)
print(location)                 # (37.5, 127.0)
print(location[0])              # 37.5   (인덱싱은 리스트와 똑같이)
print(type(location))           # <class 'tuple'>

# 언패킹: 묶음을 한 번에 풀어 변수에 담기
lat, lng = location
print(lat)                      # 37.5
print(lng)                      # 127.0

# 두 값 동시에 교환(스왑) — 튜플 언패킹의 깔끔한 활용
a = 10
b = 20
a, b = b, a
print(a, b)                     # 20 10

# 튜플은 '불변' — 인덱싱으로 읽기는 되지만 자리를 고치진 못한다
point = (1, 2)
print(point[0])                 # 1
# point[0] = 99   # 이 줄은 에러! (b1_tuple_error.py 에서 직접 확인)
