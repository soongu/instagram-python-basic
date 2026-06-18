# src/c_functions/c1_mutable_default.py

# 함정! 기본값으로 빈 리스트를 쓰면 호출마다 그 리스트가 공유돼요.
def add_tag_bug(tag, tags=[]):
    tags.append(tag)
    return tags


print(add_tag_bug("일상"))     # ['일상']
print(add_tag_bug("여행"))     # ['일상', '여행']   비어 있어야 하는데 누적됐어요
print(add_tag_bug("맛집"))     # ['일상', '여행', '맛집']


# 해결: 기본값은 None 으로 두고, 함수 안에서 새 리스트를 만들어요.
def add_tag(tag, tags=None):
    if tags is None:
        tags = []
    tags.append(tag)
    return tags


print(add_tag("일상"))         # ['일상']
print(add_tag("여행"))         # ['여행']   매번 새로 시작!
print(add_tag("맛집"))         # ['맛집']
