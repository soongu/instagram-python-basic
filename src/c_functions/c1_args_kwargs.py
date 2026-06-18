# src/c_functions/c1_args_kwargs.py

# *args: 여분의 위치 인자를 튜플로 모아요.
def total_likes(*likes):
    return sum(likes)


print(total_likes(120, 8500, 320))    # 8940
print(total_likes(50, 50))             # 100
print(total_likes())                   # 0


# 우리가 써온 print 도 개수 제한 없이 받죠 — *args 의 예예요.
print("a", "b", "c")                   # a b c


# **kwargs: 여분의 키워드 인자를 딕셔너리로 모아요.
def make_profile(**info):
    return info


print(make_profile(name="민지", city="서울"))   # {'name': '민지', 'city': '서울'}


def describe(**info):
    for key, value in info.items():
        print(f"{key}: {value}")


describe(name="재훈", followers=1240, job="개발자")
# name: 재훈
# followers: 1240
# job: 개발자
