# src/a_intro/a3_popular_count_solution.py
# [심화] 피드 인기글 세기

likes_data = "8900 320 15000 87 1200".split()
popular_count = 0

for likes_str in likes_data:
    likes = int(likes_str)
    if likes >= 1000:
        popular_count = popular_count + 1

print(f"인기글은 총 {popular_count}개")
