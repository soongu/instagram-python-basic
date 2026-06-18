# src/c_functions/c1_params.py

# 매개변수를 여러 개 받을 수 있어요.
def post_caption(username, text):
    return f"@{username}: {text}"


print(post_caption("민지", "오늘 날씨 좋다"))   # @민지: 오늘 날씨 좋다


# 값을 여러 개 돌려주면 튜플로 묶여 나와요 (지난 시간 튜플 기억하시죠).
def like_stats(likes):
    grade = "인기" if likes >= 1000 else "일반"
    return likes, grade


count, label = like_stats(8500)     # 튜플 언패킹으로 한 번에 받기
print(count, label)                 # 8500 인기


# return 이 없는 함수는 None 을 돌려줘요.
def show(text):
    print(text)


result = show("hello")              # hello
print(result)                       # None
print(type(result))                 # <class 'NoneType'>
