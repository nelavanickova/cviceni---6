# def analyze_password(password, min_length, require_digit ):
#     is_strong = True
#     score_percent = ""
#     missing_rules = ""
#
#     if len(password) >= min_length:
#         for i in password:
#
#             if i.isdigit():
#                 is_strong = True
#                 score_percent = "100%"
#                 missing_rules = "vše splněno"
#             else:
#                 is_strong = False
#                 score_percent = "50%"
#                 missing_rules = "neobsahuje čislici"
#
#     else:
#         is_strong = False
#         score_percent = "0%"
#         missing_rules = "nesplnuje minimalni delku"
#
#         for i in password:
#             if i.isdigit():
#                 is_strong = True
#                 score_percent = "50%"
#                 missing_rules = "obsahuje cislo, nesplnuje delku"
#             else:
#                 is_strong = False
#                 score_percent = "0%"
#                 missing_rules = "neobsahuje čislici ani nespnuje delku"
#
#     return is_strong, score_percent, missing_rules
# print(analyze_password("heslosdcsd", 8, True ))







