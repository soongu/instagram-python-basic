# break — 반복을 즉시 멈추고 빠져나온다
# continue — 이번 회차만 건너뛰고 다음 회차로 넘어간다

tags = "#일상 #광고 #카페 #협찬 #감성".split()

# break: 광고 태그를 만나면 검사를 중단한다
for tag in tags:
    if tag == "#광고":
        print("광고 태그 발견! 검사 중단")
        break
    print(f"검사 통과: {tag}")

print("---")

# continue: 협찬 태그는 건너뛰고 나머지만 보여준다
for tag in tags:
    if tag == "#협찬":
        continue
    print(f"보여줄 태그: {tag}")

print("---")

# for-else (가볍게): break 없이 끝까지 다 돌면 else 블록이 실행된다
clean_tags = "#일상 #카페".split()

for tag in clean_tags:
    if tag == "#광고":
        print("광고 발견")
        break
else:
    print("광고 없는 깨끗한 게시물")
