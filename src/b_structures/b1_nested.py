# src/b_structures/b1_nested.py
# 리스트 안의 리스트 — 중첩 리스트

# 게시물별 좋아요 수 묶음 (게시물마다 받은 좋아요들)
feed = [
    [8900, 320, 1500],     # 1번 게시물이 받은 좋아요들
    [87, 1200],            # 2번 게시물
    [15000, 4300, 900],    # 3번 게시물
]

# 바깥 인덱스 → 안쪽 인덱스 순서로 꺼낸다
print(feed[0])             # [8900, 320, 1500]   (1번 게시물 전체)
print(feed[0][0])          # 8900                (1번 게시물의 첫 좋아요)
print(feed[2][1])          # 4300                (3번 게시물의 두 번째)

print(len(feed))           # 3   (게시물 수)
print(len(feed[0]))        # 3   (1번 게시물의 좋아요 개수)

# 중첩 for — 게시물마다 좋아요 합을 구한다
post_number = 1
for likes in feed:
    total = sum(likes)
    print(f"{post_number}번 게시물 좋아요 합계: {total}")
    post_number = post_number + 1
