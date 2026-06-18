# src/c_functions/c2_make_formatter_solution.py
# [심화] 클로저로 "나만의 포매터" 찍어내기

def make_formatter(prefix):
    def fmt(text):
        return prefix + text
    return fmt


hashtag = make_formatter("#")
mention = make_formatter("@")

print(hashtag("일상"))    # #일상
print(mention("민지"))    # @민지


# 인사말 포매터 (바깥 인자를 기억하는 클로저)
def make_greeter(greeting):
    def greet(name):
        return f"{greeting}, @{name}님!"
    return greet


hello = make_greeter("안녕하세요")
welcome = make_greeter("환영해요")

print(hello("재훈"))      # 안녕하세요, @재훈님!
print(welcome("수진"))    # 환영해요, @수진님!
