# src/a_intro/a2_strings.py
# A-2: 연산과 문자열 (Step 6~7) — 인덱싱·슬라이싱 + 문자열 메서드

username = "instagram"

# --- Step 6: 인덱싱 & 슬라이싱 ---
# 글자 하나하나에 번호(인덱스)가 붙어 있어요. 0 부터 시작!
print(f"첫 글자 [0]: {username[0]}")           # i
print(f"마지막 글자 [-1]: {username[-1]}")       # m
print(f"앞 4글자 [0:4]: {username[0:4]}")        # inst
print(f"글자 수 len(): {len(username)}")         # 9

# --- Step 7: 문자열 메서드 ---
caption = "  Hello Instagram!  "

# upper / lower — 모두 대문자 / 모두 소문자
print(f"대문자: {caption.upper()}")
print(f"소문자: {caption.lower()}")

# strip — 앞뒤 공백 제거
print(f"공백 제거: '{caption.strip()}'")

# replace — 특정 글자를 다른 글자로 바꾸기
print(f"바꾸기: {caption.replace('Instagram', '인스타그램')}")

# 문자열은 '불변' — 메서드는 새 글자를 돌려줄 뿐, 원본은 그대로!
print(f"원본은 그대로: '{caption}'")
