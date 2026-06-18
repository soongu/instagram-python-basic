# src/c_functions/c1_intro.py
# 지난 시간에 "캡션에서 해시태그 뽑기" 같은 코드를 두 번이나 짰어요.
# 한 번 정의해두고 이름만 부르면, 같은 코드를 두 번 쓰지 않아요.

def make_hashtag(word):
    return "#" + word


# 이제 이름만 부르면 됩니다.
print(make_hashtag("일상"))      # #일상
print(make_hashtag("여행"))      # #여행
print(make_hashtag("맛집"))      # #맛집


# 인사말도 함수로 묶어볼까요.
def greet(name):
    return f"안녕하세요 @{name}님"


print(greet("민지"))             # 안녕하세요 @민지님
print(greet("재훈"))             # 안녕하세요 @재훈님
