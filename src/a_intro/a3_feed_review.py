# 종합: 여러 게시물의 좋아요 수를 하나씩 훑으며 등급을 매긴다
# for(순회) + if/elif/else(갈림길) + split·int(A-2)를 한자리에 모았다
# 여러 개를 담는 "그릇"(리스트)은 다음 모듈에서 본격적으로 다룬다 — 지금은 순회만

likes_data = "8900 320 15000 87".split()

for likes_str in likes_data:
    likes = int(likes_str)   # split 결과는 글자라 계산하려면 int로 변환 (A-2)

    if likes >= 10000:
        grade = "인기 폭발"
    elif likes >= 1000:
        grade = "인기"
    elif likes >= 100:
        grade = "성장 중"
    else:
        grade = "조용한 게시물"

    print(f"좋아요 {likes}개 → {grade}")
