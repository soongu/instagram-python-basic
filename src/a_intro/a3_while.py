# while — 조건이 True인 동안 블록을 계속 반복한다
# for가 "정해진 횟수"라면, while은 "조건이 풀릴 때까지"

count = 3

while count > 0:
    print(f"{count}초 후 업로드...")
    count = count - 1   # 이 줄을 빠뜨리면 count가 영원히 3이라 무한 루프!

print("업로드 완료!")

print("---")

# 조건을 언젠가 False로 만드는 것이 핵심이다
# 아래는 좋아요가 목표치를 넘을 때까지 1씩 늘려보는 예
likes = 97

while likes < 100:
    likes = likes + 1

print(f"드디어 좋아요 {likes}개 달성")
