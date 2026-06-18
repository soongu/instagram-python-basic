# in — 어떤 값이 안에 들어있는지 확인한다 (결과는 True 또는 False)
# 문자열 안에 특정 글자/단어가 있는지 검사할 때 자주 쓴다

caption = "오늘 받은 신상 광고예요 #협찬"

if "광고" in caption:
    print("광고가 포함된 캡션이에요")
else:
    print("일반 캡션이에요")

# 글자 하나가 들어있는지도 똑같이 확인할 수 있다
if "#" in caption:
    print("해시태그가 들어있네요")

# in의 결과 자체는 True / False 값이다 (A-2 비교 결과와 같은 종류)
print("광고 포함 여부:", "광고" in caption)
