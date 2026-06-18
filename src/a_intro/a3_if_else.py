# if / else — 조건이 True면 if 블록, 아니면 else 블록이 실행된다
# 둘 중 하나는 반드시 실행되는 갈림길

likes = 320

if likes >= 1000:
    print("인기 게시물!")
else:
    print("아직 성장 중인 게시물")

print("---")

# A-2에서 배운 비교 연산자(>=, <)가 그대로 if의 조건이 된다
followers = 5000

if followers >= 10000:
    print("인플루언서 계정")
else:
    print("일반 사용자 계정")
