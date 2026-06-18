# src/a_intro/a2_likes_stats_solution.py
# [기초] 좋아요 통계 계산기

likes_mon = 120
likes_tue = 95
likes_wed = 131

total = likes_mon + likes_tue + likes_wed
day_count = 3
average = total // day_count        # 하루 평균(몫만)
remainder = total % day_count       # 평균 내고 남는 좋아요

print(f"3일 합계: {total}")
print(f"하루 평균(몫): {average}")
print(f"평균 내고 남는 좋아요: {remainder}")
print(f"최고 기록의 제곱: {likes_wed ** 2}")
