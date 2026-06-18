# src/b_structures/b1_methods.py
# 리스트에 담고 빼기 — 추가·삽입·제거 메서드

posts = ["첫 게시물", "여행 사진"]

# append: 맨 뒤에 하나 추가
posts.append("맛집 탐방")
print(posts)            # ['첫 게시물', '여행 사진', '맛집 탐방']

# insert: 원하는 자리에 끼워넣기 (인덱스, 값)
posts.insert(0, "공지글")
print(posts)            # ['공지글', '첫 게시물', '여행 사진', '맛집 탐방']

# extend: 여러 개를 한꺼번에 이어붙이기
posts.extend(["운동 기록", "독서 노트"])
print(posts)            # ['공지글', ..., '운동 기록', '독서 노트']

# pop: 맨 뒤를 꺼내며 그 값을 돌려받는다 (꺼낸 값을 쓸 수 있다)
last = posts.pop()
print(last)             # 독서 노트
print(posts)

# pop(인덱스): 특정 자리를 꺼낸다
first = posts.pop(0)
print(first)            # 공지글

# remove: 값으로 찾아서 첫 번째 하나 삭제
posts.remove("여행 사진")
print(posts)            # ['첫 게시물', '맛집 탐방', '운동 기록']

# del: 인덱스로 삭제
del posts[0]
print(posts)            # ['맛집 탐방', '운동 기록']
