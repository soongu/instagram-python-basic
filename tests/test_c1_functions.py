from c_functions.c1_intro import make_hashtag, greet
from c_functions.c1_params import post_caption, like_stats, show
from c_functions.c1_defaults import make_post, profile
from c_functions.c1_args_kwargs import total_likes, make_profile
from c_functions.c1_scope import make_tag, show_app
from c_functions.c1_mutable_default import add_tag_bug, add_tag
from c_functions.c1_docstring import make_hashtag as documented_hashtag
from c_functions.c1_format import format_post


def test_make_hashtag():
    assert make_hashtag("일상") == "#일상"


def test_greet():
    assert greet("민지") == "안녕하세요 @민지님"


def test_post_caption():
    assert post_caption("민지", "안녕") == "@민지: 안녕"


def test_like_stats_returns_tuple():
    assert like_stats(8500) == (8500, "인기")
    assert like_stats(120) == (120, "일반")


def test_show_returns_none():
    assert show("hi") is None


def test_make_post_default():
    assert make_post("첫 게시물") == "첫 게시물 (좋아요 0)"
    assert make_post("인기글", 8500) == "인기글 (좋아요 8500)"


def test_profile_keyword_order():
    assert profile(job="개발자", name="재훈", city="부산") == "재훈 / 부산 / 개발자"


def test_total_likes_varargs():
    assert total_likes(120, 8500, 320) == 8940
    assert total_likes() == 0


def test_make_profile_kwargs():
    assert make_profile(name="민지", city="서울") == {"name": "민지", "city": "서울"}


def test_scope_local_and_global_read():
    assert make_tag() == "#일상"
    assert show_app() == "앱 이름: Instagram"


def test_mutable_default_bug_accumulates():
    # 버그 함수는 같은 리스트 객체를 공유해 호출마다 누적된다.
    len_before = len(add_tag_bug("A"))
    len_after = len(add_tag_bug("B"))
    assert len_after == len_before + 1
    # 두 번의 호출이 같은 리스트 객체를 돌려준다는 게 버그의 핵심.
    assert add_tag_bug("C") is add_tag_bug("D")


def test_add_tag_fresh_each_call():
    # 고친 함수는 호출마다 새 리스트를 만든다.
    assert add_tag("일상") == ["일상"]
    assert add_tag("여행") == ["여행"]


def test_documented_hashtag_has_docstring():
    assert documented_hashtag.__doc__ is not None
    assert documented_hashtag("여행") == "#여행"


def test_format_post_capstone():
    result = format_post("민지", "카페", 8500, "일상", "카페", location="서울")
    lines = result.split("\n")
    assert lines[0] == "@민지"
    assert lines[1] == "카페"
    assert "#일상 #카페" in result
    assert "좋아요 8500개" in result
    assert "location: 서울" in result
