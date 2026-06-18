# src/c_functions/c1_scope.py

# 함수 안에서 만든 변수는 그 안에서만 살아요 (지역 변수).
def make_tag():
    tag = "#일상"
    return tag


print(make_tag())          # #일상
# print(tag)               # 함수 밖에선 tag 를 몰라요 — NameError 가 나요


# 함수 밖 변수는 함수 안에서 읽을 수 있어요 (전역 변수).
app_name = "Instagram"


def show_app():
    return f"앱 이름: {app_name}"


print(show_app())          # 앱 이름: Instagram


# 함수 안에서 밖의 변수를 바꾸려면 global 이 필요해요 (꼭 필요할 때만).
view_count = 0


def add_view():
    global view_count
    view_count = view_count + 1


add_view()
add_view()
print(view_count)          # 2
