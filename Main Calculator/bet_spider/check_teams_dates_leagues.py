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
    # elif ((dictionary_1["team_1"].replace("-", "").replace("_", "").replace(" ", "")[6:12].lower() in
    #       dictionary_2["team_1"].replace("-", "").replace("_", "").replace(" ", "")[6:12].lower()) and
    #       (dictionary_1["team_2"].replace("-", "").replace("_", "").replace(" ", "")[6:12].lower() in
    #       dictionary_2["team_2"].replace("-", "").replace("_", "").replace(" ", "")[6:12].lower())) or \
    #         ((dictionary_2["team_1"].replace("-", "").replace("_", "").replace(" ", "")[6:12].lower() in
    #          dictionary_1["team_1"].replace("-", "").replace("_", "").replace(" ", "")[6:12].lower()) and
    #          (dictionary_2["team_2"].replace("-", "").replace("_", "").replace(" ", "")[6:12].lower() in
    #           (dictionary_1["team_2"].replace("-", "").replace("_", "").replace(" ", "")[6:12].lower()))):
    #     return True

    else:
        # # return False
        # try:
        #     dictionary_1_team1_1 = dictionary_1['team_1'].split(" ")[0]
        #     dictionary_1_team1_2 = dictionary_1['team_1'].split(" ")[1]
        # except:
        #     dictionary_1_team1_1 = dictionary_1['team_1']
        #     dictionary_1_team1_2 = dictionary_1['team_1']
        # try:
        #     dictionary_1_team2_1 = dictionary_1['team_2'].split(" ")[0]
        #     dictionary_1_team2_2 = dictionary_1['team_2'].split(" ")[1]
        # except:
        #     dictionary_1_team2_1 = dictionary_1['team_2']
        #     dictionary_1_team2_2 = dictionary_1['team_2']
        # try:
        #     dictionary_2_team1_1 = dictionary_2['team_1'].split(" ")[0]
        #     dictionary_2_team1_2 = dictionary_2['team_1'].split(" ")[1]
        # except:
        #     dictionary_2_team1_1 = dictionary_2['team_1']
        #     dictionary_2_team1_2 = dictionary_2['team_1']
        # try:
        #     dictionary_2_team2_1 = dictionary_2['team_2'].split(" ")[0]
        #     dictionary_2_team2_2 = dictionary_2['team_2'].split(" ")[1]
        # except:
        #     dictionary_2_team2_1 = dictionary_2['team_2']
        #     dictionary_2_team2_2 = dictionary_2['team_2']
        # try:
        #     print(dictionary_1_team1_1)
        #     print(dictionary_1_team1_2)
        #     print(dictionary_1_team2_1)
        #     print(dictionary_1_team2_2)
        #     print(dictionary_2_team1_1)
        #     print(dictionary_2_team1_2)
        #     print(dictionary_2_team2_1)
        #     print(dictionary_2_team2_2)
        #     if (((dictionary_1_team1_1 in dictionary_2_team1_2) or (dictionary_1_team1_2 in dictionary_2_team1_1)) and ((dictionary_2_team1_2 in
        #                                                                                                                  dictionary_1_team1_1) or (
        #             dictionary_2_team1_1 in dictionary_1_team1_2))) and (((dictionary_1_team2_1 in dictionary_2_team2_2) or (dictionary_1_team2_2 in
        #                                                                                                                       dictionary_2_team2_1)) and
        #                                                                  ((dictionary_2_team2_2 in dictionary_1_team2_1) or (dictionary_2_team2_1 in
        #                                                                                                                       dictionary_1_team2_2))):
        #         return True
        #     else:
        #         return False
        # except:pass
        team_1 = dictionary_1["team_1"]   #  Levante UD
        team_12 = dictionary_2["team_1"]  # UD Levante
        team_2 = dictionary_1['team_2']   # "Huessa"
        team_21 = dictionary_2['team_2']  # "Huessa SD"
        # print(team_1)
        # print(team_12)
        # print(team_2)
        # print(team_21)

        team_1_dictionary_1 = team_1.split(" ")  # Levante UD
        team_1_dictionary_2 = team_12.split(" ")  # UD Levante

        team_2_dictionary_1 = team_2.split(" ")  # Hueassa
        team_2_dictionary_2 = team_21.split(" ")  # Hueassa SD

        first_team = False
        second_team = False

        # Team_1
        if (len(team_1_dictionary_1) > 1) and (len(team_1_dictionary_2) > 1):
            if (team_1_dictionary_1[0] in team_1_dictionary_2) and (team_1_dictionary_1[1] in team_1_dictionary_2):
                first_team = True
                # print("Same Teams")

        elif (len(team_1_dictionary_1) == 1) and (len(team_1_dictionary_2) > 1):
            if ((team_1_dictionary_1[0] in team_1_dictionary_2[0]) or (team_1_dictionary_2[0] in team_1_dictionary_1[0])) or \
                    ((team_1_dictionary_1[0] in team_1_dictionary_2[1]) or (team_1_dictionary_2[1] in team_1_dictionary_1[0])):
                first_team = True
                # print("Same Teams")

        elif (len(team_1_dictionary_1) > 1) and (len(team_1_dictionary_2) == 1):
            if (team_1_dictionary_1[0] in team_1_dictionary_2[0]) or (team_1_dictionary_1[1] in team_1_dictionary_2[0]):
                first_team = True
                # print("Same Teams")

        elif (len(team_1_dictionary_1) == 1) and (len(team_1_dictionary_2) == 1):
            if (team_1_dictionary_1[0] in team_1_dictionary_2[0]) or (team_1_dictionary_2[0] in team_1_dictionary_1[0]):
                first_team = True
                # print("Same Teams")

        # Team_2
        if (len(team_2_dictionary_1) > 1) and (len(team_2_dictionary_2) > 1):
            if (team_2_dictionary_1[0] in team_2_dictionary_2) and (team_2_dictionary_1[1] in team_2_dictionary_2):
                second_team = True
                # print("Same Teams")

        elif (len(team_2_dictionary_1) == 1) and (len(team_2_dictionary_2) > 1):
            if ((team_2_dictionary_1[0] in team_2_dictionary_2[0]) or (team_2_dictionary_2[0] in team_2_dictionary_1[0])) or \
                    ((team_2_dictionary_1[0] in team_2_dictionary_2[1]) or (team_2_dictionary_2[1] in team_2_dictionary_1[0])):
                second_team = True
                # print("Same Teams")

        elif (len(team_2_dictionary_1) > 1) and (len(team_2_dictionary_2) == 1):
            if (team_2_dictionary_1[0] in team_2_dictionary_2[0]) or (team_2_dictionary_1[1] in team_2_dictionary_2[0]):
                second_team = True
                # print("Same Teams")

        elif (len(team_1_dictionary_1) == 1) and (len(team_1_dictionary_2) == 1):
            if (team_2_dictionary_1[0] in team_2_dictionary_2[0]) or (team_2_dictionary_2[0] in team_2_dictionary_1[0]):
                second_team = True
                # print("Same Teams")

        if first_team and second_team:
            return True
        else:
            return False


# dictio_1 = {"team_1": "UD Levante",
#             "team_2": "SD Huesca"}
#
# dictio_2 = {"team_1": "Levante UD",
#             "team_2": "Huesca"}

# print(live_match_check(dictio_1, dictio_2))
# TEST
# team_1 = "Levante UD"
# team_12 = "UD Levante"
# team_2 = "Huessa"
# team_21 = "Huessa SD"
#
# team_1_dictionary_1 = team_1.split(" ")  # Levante UD
# team_1_dictionary_2 = team_12.split(" ") # UD Levante
#
# team_2_dictionary_1 = team_2.split(" ")  # Hueassa
# team_2_dictionary_2 = team_21.split(" ")  # Hueassa SD
#
# first_team = False
# second_team = False
#
# # Team_1
# if (len(team_1_dictionary_1) > 1) and (len(team_1_dictionary_2) > 1):
#     if (team_1_dictionary_1[0] in team_1_dictionary_2) and (team_1_dictionary_1[1] in team_1_dictionary_2):
#         first_team = True
#         # print("Same Teams")
#
# elif(len(team_1_dictionary_1) == 1) and (len(team_1_dictionary_2) > 1):
#     if ((team_1_dictionary_1[0] in team_1_dictionary_2[0]) or (team_1_dictionary_2[0] in team_1_dictionary_1[0])) or \
#             ((team_1_dictionary_1[0] in team_1_dictionary_2[1]) or (team_1_dictionary_2[1] in team_1_dictionary_1[0])):
#         first_team = True
#         # print("Same Teams")
#
# elif(len(team_1_dictionary_1) > 1) and (len(team_1_dictionary_2) == 1):
#     if (team_1_dictionary_1[0] in team_1_dictionary_2[0]) or (team_1_dictionary_1[1] in team_1_dictionary_2[0]):
#         first_team = True
#         # print("Same Teams")
#
# elif(len(team_1_dictionary_1) == 1) and (len(team_1_dictionary_2) == 1):
#     if (team_1_dictionary_1[0] in team_1_dictionary_2[0]) or (team_1_dictionary_2[0] in team_1_dictionary_1[0]):
#         first_team = True
#         # print("Same Teams")
#
#
# # Team_2
# if (len(team_2_dictionary_1) > 1) and (len(team_2_dictionary_2) > 1):
#     if (team_2_dictionary_1[0] in team_2_dictionary_2) and (team_2_dictionary_1[1] in team_2_dictionary_2):
#         second_team = True
#         # print("Same Teams")
#
# elif(len(team_2_dictionary_1) == 1) and (len(team_2_dictionary_2) > 1):
#     if ((team_2_dictionary_1[0] in team_2_dictionary_2[0]) or (team_2_dictionary_2[0] in team_2_dictionary_1[0])) or \
#             ((team_2_dictionary_1[0] in team_2_dictionary_2[1]) or (team_2_dictionary_2[1] in team_2_dictionary_1[0])):
#         second_team = True
#         # print("Same Teams")
#
# elif(len(team_2_dictionary_1) > 1) and (len(team_2_dictionary_2) == 1):
#     if (team_2_dictionary_1[0] in team_2_dictionary_2[0]) or (team_2_dictionary_1[1] in team_2_dictionary_2[0]):
#         second_team = True
#         # print("Same Teams")
#
# elif(len(team_1_dictionary_1) == 1) and (len(team_1_dictionary_2) == 1):
#     if (team_2_dictionary_1[0] in team_2_dictionary_2[0]) or (team_2_dictionary_2[0] in team_2_dictionary_1[0]):
#         second_team = True
#         # print("Same Teams")
#
# if first_team and second_team:
#     print("Same Teams")
# else:
#     print("Not the same teams")







