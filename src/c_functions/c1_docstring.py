# src/c_functions/c1_docstring.py

def make_hashtag(word):
    """단어 앞에 #을 붙여 해시태그 문자열을 만든다.

    word: 해시태그로 만들 단어 (예: "일상")
    반환: "#" 가 붙은 문자열 (예: "#일상")
    """
    return "#" + word


# docstring 은 함수의 __doc__ 에 저장돼요.
print(make_hashtag.__doc__)

# REPL 에서 help(make_hashtag) 를 쳐보면 같은 설명이 깔끔하게 나와요.

print(make_hashtag("여행"))    # #여행
