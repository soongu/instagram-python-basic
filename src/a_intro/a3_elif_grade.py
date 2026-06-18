# elif — 갈래가 셋 이상일 때. 위에서부터 차례로 검사해 처음 맞는 곳만 실행된다
# 한 번 맞으면 나머지 elif/else는 건너뛴다

likes = 4500

if likes >= 10000:
    grade = "인기 폭발"
elif likes >= 1000:
    grade = "인기"
elif likes >= 100:
    grade = "성장 중"
else:
    grade = "조용한 게시물"

print(f"좋아요 {likes}개 → {grade}")

# 주의: 조건은 위에서부터 순서대로 검사된다
# 만약 >= 100을 맨 위에 두면, 1000도 10000도 전부 거기서 걸려버린다
