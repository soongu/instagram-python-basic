# src/c_functions/c2_closure.py
# 함수 안에서 함수를 만들어 돌려주면, 안쪽 함수는 바깥 변수를 "기억" 해요.
# 이렇게 바깥 변수를 기억하는 함수를 클로저(closure) 라고 불러요.

def make_multiplier(n):
    def multiply(x):
        return x * n      # 바깥의 n 을 기억!
    return multiply


double = make_multiplier(2)
triple = make_multiplier(3)

print(double(10))     # 20
print(triple(10))     # 30
print(double(7))      # 14


# 좋아요에 가중치를 주는 함수를 찍어내는 함수
def make_booster(rate):
    def boost(likes):
        return int(likes * rate)
    return boost


vip_boost = make_booster(1.5)
print(vip_boost(100))     # 150
print(vip_boost(8500))    # 12750
