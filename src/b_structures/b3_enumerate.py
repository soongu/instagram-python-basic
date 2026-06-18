# src/b_structures/b3_enumerate.py
posts = ["첫 게시물", "여행 사진", "맛집 후기"]

# 지난 시간 방식: 번호를 직접 세야 했다
i = 0
for post in posts:
    print(i, post)
    i += 1

print("---")

# enumerate: 번호(index)와 값을 함께 돈다
for idx, post in enumerate(posts):
    print(idx, post)

print("---")

# start=1 로 1번부터 매기기
for rank, post in enumerate(posts, start=1):
    print(f"{rank}위: {post}")
