# src/b_structures/b3_zip.py
names = ["jaehoon", "minji", "seungwoo"]
followers = [1240, 8500, 320]

# zip: 두 리스트를 짝지어 함께 돈다
for name, count in zip(names, followers):
    print(f"@{name}: 팔로워 {count}명")

print("---")

# 두 리스트를 딕셔너리로 (Step 3 인덱스 방식보다 깔끔)
profile = dict(zip(names, followers))
print("프로필 딕셔너리:", profile)

print("---")

# 길이가 다르면 짧은 쪽에 맞춰 멈춘다
tags = ["#일상", "#여행"]
likes = [120, 8500, 320]
for tag, like in zip(tags, likes):
    print(tag, like)
