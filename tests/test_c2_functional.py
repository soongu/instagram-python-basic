from c_functions.c2_higher_order import shout, apply_twice, add_one
from c_functions.c2_lambda import (
    add_one_lambda,
    times,
    hello as lambda_hello,
    label,
)
from c_functions.c2_map import bonus, tags, tags_comp
from c_functions.c2_filter import popular, non_empty, popular_comp
from c_functions.c2_sorted import by_likes, top, by_len, most
from c_functions.c2_closure import make_multiplier, make_booster
from c_functions.c2_functools import total, biggest, square, cube
from c_functions.c2_caption import cards
from c_functions.c2_caption_transform_solution import trimmed, tagged, lengths
from c_functions.c2_top_posts_solution import ranked, best
from c_functions.c2_make_formatter_solution import make_formatter, make_greeter


# Step 1 — 고차 함수
def test_function_as_value():
    assert shout("hi") == "HI!"


def test_apply_twice():
    assert apply_twice(shout, "hi") == "HI!!"
    assert apply_twice(add_one, 10) == 12


# Step 2 — 람다
def test_lambda_equals_def():
    assert add_one_lambda(10) == 11


def test_lambda_two_args():
    assert times(3, 4) == 12


def test_lambda_no_arg():
    assert lambda_hello() == "안녕하세요"


def test_lambda_ternary_label():
    assert label(8500) == "인기"
    assert label(120) == "일반"


# Step 3 — map
def test_map_bonus():
    assert bonus == [1200, 85000, 3200, 92000]


def test_map_tags_matches_comprehension():
    assert tags == ["#일상", "#여행", "#맛집"]
    assert tags == tags_comp


# Step 4 — filter
def test_filter_popular():
    assert popular == [8500, 9200]
    assert popular == popular_comp


def test_filter_non_empty():
    assert non_empty == ["첫 게시물", "여행 중", "맛집 탐방"]


# Step 5 — sorted(key=)
def test_sorted_ascending():
    assert by_likes[0]["title"] == "노을"
    assert by_likes[-1]["title"] == "오늘의 일상"


def test_sorted_reverse():
    assert top[0]["title"] == "오늘의 일상"
    assert [p["title"] for p in top] == ["오늘의 일상", "여행 사진", "맛집", "노을"]


def test_sorted_by_length_is_stable():
    assert [p["title"] for p in by_len] == ["노을", "맛집", "여행 사진", "오늘의 일상"]


def test_max_with_key():
    assert most["title"] == "오늘의 일상"


# Step 6 — 클로저
def test_closure_multiplier():
    double = make_multiplier(2)
    triple = make_multiplier(3)
    assert double(10) == 20
    assert triple(10) == 30
    assert double(7) == 14


def test_closure_booster():
    vip = make_booster(1.5)
    assert vip(100) == 150
    assert vip(8500) == 12750


# Step 7 — functools
def test_reduce_total():
    assert total == 18140


def test_reduce_biggest():
    assert biggest == 9200


def test_partial_square_cube():
    assert square(5) == 25
    assert cube(2) == 8


# Step 8 — 캡스톤
def test_caption_pipeline():
    assert cards == ["오늘의 일상 (좋아요 9200)", "여행 사진 (좋아요 8500)"]


# 과제 [기초]
def test_solution_caption_transform():
    assert trimmed == ["첫 게시물", "여행 중", "맛집 탐방"]
    assert lengths == [5, 4, 5]
    assert tagged[0] == "첫 게시물 #인스타"


# 과제 [응용]
def test_solution_top_posts():
    assert [p["title"] for p in ranked] == ["오늘의 일상", "여행 사진", "카페 투어"]
    assert best["title"] == "오늘의 일상"


# 과제 [심화]
def test_solution_make_formatter():
    hashtag = make_formatter("#")
    assert hashtag("일상") == "#일상"
    greeter = make_greeter("안녕하세요")
    assert greeter("재훈") == "안녕하세요, @재훈님!"
