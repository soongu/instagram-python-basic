# src/c_functions/c1_basic_solution.py
# [기초] 나만의 함수 만들기 — def · 매개변수 · return

def greet(username):
    return f"안녕하세요 @{username}님, 환영해요!"


def make_hashtag(word):
    return "#" + word


def like_label(likes):
    return "인기" if likes >= 1000 else "일반"


print(greet("minji"))
print(make_hashtag("여행"))
print(like_label(8500))
print(like_label(300))
