# src/b_structures/b1_sort.py
# 줄 세우고 세어보기 — 정렬·탐색·집계

likes = [8900, 320, 15000, 87, 1200]

# sorted(): 정렬된 '새 리스트' 를 돌려준다 (원본은 그대로)
print(sorted(likes))            # [87, 320, 1200, 8900, 15000]
print(likes)                    # [8900, 320, 15000, 87, 1200]  (원본 유지)

# sort(): 원본을 직접 정렬한다 (돌려주는 값 없음)
likes.sort()
print(likes)                    # [87, 320, 1200, 8900, 15000]

# 큰 순서로 — reverse=True
likes.sort(reverse=True)
print(likes)                    # [15000, 8900, 1200, 320, 87]

# reverse(): 순서만 통째로 뒤집기
nums = [1, 2, 3]
nums.reverse()
print(nums)                     # [3, 2, 1]

# in: 들어있나? (지난 시간 문자열에서 봤던 그 in)
print(15000 in likes)           # True
print(50 in likes)              # False

# index: 그 값이 몇 번째? / count: 몇 번 나오나?
print(likes.index(8900))        # 1
votes = [1, 1, 2, 1, 3]
print(votes.count(1))           # 3

# 집계 — 합·최대·최소
print(sum(likes))               # 25507
print(max(likes))               # 15000
print(min(likes))               # 87
