# src/a_intro/a1_errors_demo.py
# 처음 코딩을 시작하면 "빨간 글씨(에러 메시지)"를 자주 만납니다.
# 무서워할 필요 없어요. 파이썬은 무엇이 잘못됐는지 친절하게 알려주고,
# 종종 "혹시 이걸 쓰려던 거 아니에요?(Did you mean?)" 하고 정답까지 제안해 줍니다.

# 아래는 "올바르게 동작하는" 버전입니다. 실행하면 정상으로 출력돼요.
username = "jaehoon"
print(username)

# 흔한 오타 예시 1 — 변수 이름 오타
#   username 을 usernmae 라고 잘못 적으면 NameError 가 납니다.
#   print(usernmae)   # NameError: name 'usernmae' is not defined. Did you mean: 'username'?

# 흔한 오타 예시 2 — 함수 이름 오타
#   print 를 prnt 라고 잘못 적으면 NameError 가 납니다.
#   prnt(username)    # NameError: name 'prnt' is not defined. Did you mean: 'print'?

# 흔한 오타 예시 3 — 괄호를 안 닫음
#   print(username    # SyntaxError: '(' was never closed
