# src/c_functions/c1_profile_builder_solution.py
# [심화] 프로필 빌더 — **kwargs 와 가변 기본값 함정 피하기

def build_profile(username, tags=None, **extra):
    if tags is None:
        tags = []
    tags.append("신규")
    profile = {"username": username, "tags": tags}
    for key, value in extra.items():
        profile[key] = value
    return profile


print(build_profile("minji", city="서울", job="디자이너"))
print(build_profile("jaehoon"))
print(build_profile("yuna", job="개발자"))
