# src/a_intro/a3_grade_judge_solution.py
# [기초] 좋아요 등급 판정기

likes = 4500   # 값을 바꿔가며 네 등급이 다 나오는지 확인해 보세요

if likes >= 10000:
    grade = "인기 폭발"
elif likes >= 1000:
    grade = "인기"
elif likes >= 100:
    grade = "성장 중"
else:
    grade = "조용한 게시물"

print(f"좋아요 {likes}개 → {grade}")
