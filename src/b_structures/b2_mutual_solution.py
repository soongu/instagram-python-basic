# src/b_structures/b2_mutual_solution.py
# [심화] 맞팔과 추천 친구 찾기

# 1) 내 팔로우 관계
i_follow = {"minji", "seungwoo", "yuna", "dohyun"}
follows_me = {"minji", "yuna", "jisoo"}

# 2) 맞팔(교집합) + 나만 팔로우(차집합)
mutual = i_follow & follows_me
only_me = i_follow - follows_me
print(f"맞팔: {len(mutual)}명")
print(f"나만 팔로우: {len(only_me)}명")

# 3) 추천 친구 — 친구(minji)가 팔로우하는 사람 중 내가 아직 안 하는 사람
minji_follows = {"yuna", "jisoo", "haeun"}
recommend = minji_follows - i_follow
print(f"추천 친구: {len(recommend)}명")

# 4) 중복 좋아요 정리 — 진짜 좋아요 누른 사람 수
likers = ["minji", "jaehoon", "minji", "seungwoo", "jaehoon"]
print(f"진짜 좋아요: {len(set(likers))}명")
