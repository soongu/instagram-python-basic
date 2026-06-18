# src/b_structures/b3_nested.py
# 피드: 회원별 게시물 좋아요 (리스트 안의 리스트)
feed = [
    [120, 300, 90],       # jaehoon 의 게시물 3개
    [8500, 12000],        # minji 의 게시물 2개
    [320, 150, 400, 60],  # seungwoo 의 게시물 4개
]

# 지난 시간 방식: for 두 번으로 펼치기
flat = []
for posts in feed:
    for like in posts:
        flat.append(like)
print("for 로 펼친 결과:", flat)

# 중첩 컴프리헨션으로 한 줄에 펼치기 (왼쪽 for 가 바깥, 오른쪽 for 가 안쪽)
flat2 = [like for posts in feed for like in posts]
print("컴프리헨션으로 펼친 결과:", flat2)
print("전체 게시물 수:", len(flat2))

# 펼치면서 조건도 — 1000 넘는 것만
hits = [like for posts in feed for like in posts if like > 1000]
print("전체 중 인기 게시물:", hits)
