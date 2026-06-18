# src/a_intro/a2_profile_card_solution.py
# [응용] 프로필 카드 만들기

username = input("사용자 이름: ")
likes_text = input("총 좋아요 수: ")
rating_text = input("평점: ")

likes = int(likes_text)
rating = float(rating_text)

card = f"""[프로필 카드]
이름   : @{username}
좋아요 : {likes:,}
평점   : {rating:.2f}"""
print(card)
