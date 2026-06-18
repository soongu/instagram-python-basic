# src/c_functions/c2_higher_order.py
# 지난 시간엔 함수를 "만들어서 호출" 했어요.
# 그런데 파이썬에서 함수는 그 자체로 하나의 "값" 이에요.
# 값이니까 변수에 담을 수도, 다른 함수에 넘길 수도 있어요.

def shout(text):
    return text.upper() + "!"


# 함수를 변수에 담아봅시다 (괄호 () 없이 이름만!)
my_func = shout
print(my_func("hello"))        # HELLO!

# print 도 사실 값이라 변수에 담겨요.
say = print
say("함수도 값이에요")          # 함수도 값이에요


# 함수를 "인자로 받는" 함수 = 고차 함수(higher-order function)
def apply_twice(func, value):
    return func(func(value))


print(apply_twice(shout, "hi"))    # HI!!


def add_one(n):
    return n + 1


print(apply_twice(add_one, 10))    # 12
