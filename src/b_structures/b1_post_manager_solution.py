# src/b_structures/b1_post_manager_solution.py
# [응용] 게시물 목록 관리하기

posts = ["첫 게시물", "여행 사진"]
print(f"시작: {posts} ({len(posts)}개)")

# 새 게시물 추가
posts.append("맛집 탐방")
print(f"추가 후: {posts} ({len(posts)}개)")

# 공지글을 맨 앞에 끼워넣기
posts.insert(0, "공지글")
print(f"공지 후: {posts} ({len(posts)}개)")

# 맨 뒤 게시물 꺼내기
removed = posts.pop()
print(f"삭제된 게시물: {removed}")
print(f"삭제 후: {posts} ({len(posts)}개)")
