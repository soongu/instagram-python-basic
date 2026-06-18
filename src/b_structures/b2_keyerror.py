# src/b_structures/b2_keyerror.py
# 없는 이름표를 부르면? — 에러가 난다 (에러는 친구!)

profile = {"name": "jaehoon", "followers": 8500}
print(profile["age"])   # 'age' 라는 이름표는 없다 → KeyError
