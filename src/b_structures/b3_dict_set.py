# src/b_structures/b3_dict_set.py
names = ["jaehoon", "minji", "seungwoo"]
followers = [1240, 8500, 320]

# 딕셔너리 컴프리헨션 — 이름표: 값
name_lengths = {name: len(name) for name in names}
print("이름 길이:", name_lengths)

# 두 리스트를 인덱스로 짝지어 딕셔너리로 (Step 7 zip 으로 더 깔끔해질 예정)
profile = {names[i]: followers[i] for i in range(len(names))}
print("프로필:", profile)

# 집합 컴프리헨션 — # 떼면서 중복 자동 제거
tags = ["#일상", "#여행", "#일상", "#맛집", "#여행"]
unique_tags = {tag.replace("#", "") for tag in tags}
print("중복 없는 해시태그:", unique_tags)
print("해시태그 종류 수:", len(unique_tags))
