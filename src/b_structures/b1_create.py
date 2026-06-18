# src/b_structures/b1_create.py
# 리스트: 여러 값을 한 그릇에 순서대로 담는다

# 좋아요 수 네 개를 변수 네 개로? → 그릇 하나로!
likes = [8900, 320, 15000, 87]
print(likes)
print(type(likes))      # <class 'list'>

# 빈 리스트로 시작해서 나중에 채울 수도 있다
empty = []
print(empty)            # []

# 문자열도 담는다 — 게시물 제목 목록
posts = ["첫 게시물", "여행 사진", "맛집 탐방"]
print(posts)

# 한 그릇에 종류가 섞여도 된다 (보통은 같은 종류로 담는 게 깔끔)
mixed = ["jaehoon", 25, True]
print(mixed)            # ['jaehoon', 25, True]

# 몇 개 들어있나?
print(len(likes))       # 4

# 문자열을 글자 리스트로 쪼개기 — list()
chars = list("hello")
print(chars)            # ['h', 'e', 'l', 'l', 'o']

# 지난 시간 split() 도 사실 리스트를 만들고 있었다!
tags = "#여행 #맛집 #일상".split()
print(tags)             # ['#여행', '#맛집', '#일상']
