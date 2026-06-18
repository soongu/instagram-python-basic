# src/c_functions/c1_defaults.py

# 기본값 인자: likes 를 안 주면 0 으로 시작해요.
def make_post(caption, likes=0):
    return f"{caption} (좋아요 {likes})"


print(make_post("첫 게시물"))           # 첫 게시물 (좋아요 0)
print(make_post("인기글", 8500))        # 인기글 (좋아요 8500)


# 키워드 인자: 이름을 붙여서 넘기면 순서가 달라도 돼요.
def profile(name, city, job):
    return f"{name} / {city} / {job}"


print(profile("민지", "서울", "디자이너"))             # 민지 / 서울 / 디자이너
print(profile(job="개발자", name="재훈", city="부산"))   # 재훈 / 부산 / 개발자


# 위치 인자가 앞, 키워드 인자가 뒤에 오면 섞어 쓸 수 있어요.
print(profile("승우", job="기획자", city="대구"))        # 승우 / 대구 / 기획자
