# src/a_intro/a2_convert_error.py
# A-2: 연산과 문자열 (Step 4) — 일부러 에러를 내보는 데모
# 글자(str)와 숫자(int)를 그냥 더하면 어떤 에러가 날까요? 직접 실행해서 메시지를 읽어봐요.

likes_text = "10"            # input() 으로 받으면 글자
bonus = 5                    # 숫자
total = likes_text + bonus   # 여기서 TypeError — 글자 + 숫자는 안 돼요
print(total)
