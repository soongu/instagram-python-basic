# src/c_functions/c1_format.py

def format_post(username, caption, likes=0, *hashtags, **meta):
    """게시물 한 건을 보기 좋은 여러 줄 문자열로 포맷한다."""
    lines = [f"@{username}", caption]
    if hashtags:
        lines.append(" ".join("#" + tag for tag in hashtags))
    lines.append(f"좋아요 {likes}개")
    for key, value in meta.items():
        lines.append(f"{key}: {value}")
    return "\n".join(lines)


post = format_post("민지", "오늘 카페에 왔어요", 8500, "일상", "카페", location="서울")
print(post)
# @민지
# 오늘 카페에 왔어요
# #일상 #카페
# 좋아요 8500개
# location: 서울
