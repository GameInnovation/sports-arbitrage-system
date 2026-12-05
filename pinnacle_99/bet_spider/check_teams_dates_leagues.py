# def live_match_check(dictionary_1, dictionary_2):
#     if ((dictionary_1["league_name"].replace("-", "").replace("_", "").replace(" ", "").replace(",", "")[0:5].lower() ==
#          dictionary_2["league_name"].replace("-", "").replace("_", "").replace(" ", "").replace(",", "")[0:5].lower()) or
#         (dictionary_1["league_name"].replace("-", "").replace("_", "").replace(" ", "").replace(",", "")[-5:].lower() ==
#          dictionary_2["league_name"].replace("-", "").replace("_", "").replace(" ", "").replace(",", "")[-5:].lower())) \
#         and ((dictionary_1["team_1"].replace("-", "").replace("_", "").replace(" ", "")[0:5].lower() ==
#               dictionary_2["team_1"].replace("-", "").replace("_", "").replace(" ", "")[0:5].lower()) or
#              ((dictionary_1["team_1"].replace("-", "").replace("_", "").replace(" ", "")[-5:].lower()
#                == dictionary_2["team_1"].replace("-", "").replace("_", "").replace(" ", "")[-5:].lower()))) \
#             and ((dictionary_1["team_2"].replace("-", "").replace("_", "").replace(" ", "")[0:5].lower() ==
#                   dictionary_2["team_2"].replace("-", "").replace("_", "").replace(" ", "")[0:5].lower()) or
#                  ((dictionary_1["team_2"].replace("-", "").replace("_", "").replace(" ", "")[-5:].lower() ==
#                    dictionary_2["team_2"].replace("-", "").replace("_", "").replace(" ", "")[-5:].lower()))):
#         return True
#     else:
#         return False


# Αν Βγάλει προβλήματα, κοίτα να προσθέσεις και τα Leagues. Δύσκολο υπάρχουν διαφορές στα Leagues απο bookmaker σε bookmaker.
# Στα non live βάλε και τα Dates.
# from test import sn7, sn8
def live_match_check(dictionary_1, dictionary_2):
    if ((dictionary_1["team_1"].replace("-", "").replace("_", "").replace(" ", "")[0:5].lower() ==
         dictionary_2["team_1"].replace("-", "").replace("_", "").replace(" ", "")[0:5].lower()) or
        ((dictionary_1["team_1"].replace("-", "").replace("_", "").replace(" ", "")[-5:].lower()
          == dictionary_2["team_1"].replace("-", "").replace("_", "").replace(" ", "")[-5:].lower()))) \
            and ((dictionary_1["team_2"].replace("-", "").replace("_", "").replace(" ", "")[0:5].lower() ==
                  dictionary_2["team_2"].replace("-", "").replace("_", "").replace(" ", "")[0:5].lower()) or
                 ((dictionary_1["team_2"].replace("-", "").replace("_", "").replace(" ", "")[-5:].lower() ==
                   dictionary_2["team_2"].replace("-", "").replace("_", "").replace(" ", "")[-5:].lower()))):
        return True
    else:
        return False

# live_match_check(sn7["8"], sn8["1"])
