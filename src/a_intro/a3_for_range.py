# for + range — 정해진 횟수만큼 반복한다
# range(3)은 0, 1, 2를 차례로 내준다

for i in range(3):
    print(f"{i}번째 게시물 불러오는 중...")

print("---")

# 문자열도 한 글자씩 순회할 수 있다
for char in "love":
    print(char)

print("---")

# A-2에서 split()으로 쪼갠 해시태그를, 이제 for로 하나씩 꺼낸다
# 여러 개를 담는 "그릇"(리스트)은 다음 모듈에서 깊이 다룬다 — 지금은 순회만
caption = "#일상 #카페 #감성"

for tag in caption.split():
    print(f"태그: {tag}")
