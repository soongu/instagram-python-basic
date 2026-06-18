# src/c_functions/c1_stats_solution.py
# [응용] 게시물 좋아요 통계 함수 — *args · 기본값 · 키워드 인자

def like_stats(*likes, label="좋아요"):
    if not likes:
        return f"{label}: 데이터 없음"
    total = sum(likes)
    average = total / len(likes)
    biggest = max(likes)
    return f"{label} 합계 {total}, 평균 {average:.1f}, 최고 {biggest}"


print(like_stats(120, 8500, 320, 1500))
print(like_stats(50, 50, label="첫 주 좋아요"))
print(like_stats())
