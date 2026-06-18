# src/c_functions/c2_lambda.py
# 한 줄짜리 짧은 함수는 def 없이 lambda 로 즉석에서 만들 수 있어요.

# def 로 만든 함수
def add_one(n):
    return n + 1


# 똑같은 걸 lambda 로 (이름 없는 함수를 변수에 담음)
add_one_lambda = lambda n: n + 1

print(add_one(10))          # 11
print(add_one_lambda(10))   # 11

# 매개변수 두 개
times = lambda a, b: a * b
print(times(3, 4))          # 12

# 매개변수 없는 람다
hello = lambda: "안녕하세요"
print(hello())              # 안녕하세요

# 좋아요 수로 라벨 붙이기 (삼항 — 지난 시간 B-3)
label = lambda likes: "인기" if likes >= 1000 else "일반"
print(label(8500))          # 인기
print(label(120))           # 일반
