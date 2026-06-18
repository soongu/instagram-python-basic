# src/b_structures/b2_manager.py
# 종합 실습 — 프로필 관리 + 맞팔 찾기

# 회원 프로필 — 이름표(key)로 정보를 담는다 (값이 또 딕셔너리!)
profiles = {
    "jaehoon": {"followers": 8500, "posts": 42},
    "minji": {"followers": 12000, "posts": 88},
}

# 1) 새 회원 추가
profiles["seungwoo"] = {"followers": 320, "posts": 5}
print(f"회원 수: {len(profiles)}명")

# 2) 한 명씩 정보 출력 (items + 튜플 언패킹)
for name, info in profiles.items():
    print(f"{name}: 팔로워 {info['followers']}명, 게시물 {info['posts']}개")

# 3) 팔로워 5000명 넘는 인플루언서 세기
influencers = 0
for name, info in profiles.items():
    if info["followers"] >= 5000:
        influencers = influencers + 1
print(f"인플루언서: {influencers}명")

# 4) 맞팔 찾기 — 내가 팔로우 ∩ 나를 팔로우 (교집합)
i_follow = {"minji", "seungwoo", "yuna"}
follows_me = {"minji", "yuna", "jisoo"}
mutual = i_follow & follows_me
print(f"맞팔: {len(mutual)}명")
