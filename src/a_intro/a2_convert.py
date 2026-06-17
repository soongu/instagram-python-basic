# src/a_intro/a2_convert.py
# A-2: 연산과 문자열 (Step 4) — 형 변환 (int / str / float)
# 지난 시간 input() 으로 받은 값은 항상 글자(str)였어요.
# 계산하려면 숫자로 바꿔야 합니다. 여기서는 input() 대신 글자 값을 직접 넣어 흉내 냅니다.

age_text = "25"          # input("나이: ") 로 받으면 이렇게 글자로 들어와요
print(f"age_text 의 종류: {type(age_text)}")        # <class 'str'>

# 글자끼리 + 는 '이어붙이기' 라서 계산이 안 돼요
two_texts = "25" + "10"
print(f'"25" + "10" (글자 이어붙이기): {two_texts}')  # 2510

# int() 로 글자를 정수로 바꾼 뒤 계산
age = int(age_text)
next_age = age + 1
print(f"int 로 바꾼 뒤 +1: {next_age}")              # 26

# 숫자끼리는 진짜 덧셈
two_numbers = 25 + 10
print(f"25 + 10 (숫자 덧셈): {two_numbers}")          # 35

# str() 로 숫자를 글자로 바꾸기
likes = 206
likes_text = str(likes)
print("str 로 바꾼 좋아요: " + likes_text + "개")     # 글자끼리 이어붙이기 OK

# float() 로 소수 글자를 실수로
height_text = "175.5"
height = float(height_text)
print(f"float 로 바꾼 키: {height} (종류: {type(height)})")
