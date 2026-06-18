# src/b_structures/b3_profile_solution.py
# [심화] 프로필 만들기 — zip 으로 dict, enumerate 순위, 제너레이터 합계
names = ["jaehoon", "minji", "seungwoo", "yuna"]
followers = [1240, 8500, 320, 5600]

# 1) 두 리스트를 딕셔너리로
profile = dict(zip(names, followers))
print("프로필:", profile)

# 2) 순위 매기기 (enumerate, 1번부터)
for rank, name in enumerate(names, start=1):
    print(f"{rank}번 회원: @{name}")

# 3) 전체 팔로워 합계 (제너레이터 표현식 — 리스트를 따로 안 만든다)
total = sum(follower for follower in followers)
print("전체 팔로워 합계:", total)

# 4) 팔로워 5000 넘는 인플루언서만 (zip + 필터)
influencers = [name for name, count in zip(names, followers) if count > 5000]
print("인플루언서:", influencers)
