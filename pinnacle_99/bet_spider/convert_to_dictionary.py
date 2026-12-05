# import json
# from pprint import pprint
#
# new_dict_opap = {}
# new_dict_pinnacle = {}
# # # Αυτό δημιουργεί το Json..
# # def write_to_json(filename, data_dictionary):
# #     f = open(filename, 'w')
# #     f.write(json.dumps(data_dictionary))
# #     f.close()
#
# both_teams_to_score_pinnacle = {"1": {'Date': 'Saturday, November 28, 2020, 21:45',

#                                          'both_teams_to_score_no': 'No: 2.360',
#                                          'both_teams_to_score_yes': 'Yes: 1.645',
#                                          'field': 'BOTH TEAMS TO SCORE PINNACLE',
#                                          'league_name': 'Italy - Serie A',
#                                          'team_1': 'Atalanta BC',
#                                          'team_2': 'Hellas Verona FC'},
#                                 "2": {'Date': 'Sunday, November 29, 2020, 13:30',

#                                          'both_teams_to_score_no': 'No: 2.100',
#                                          'both_teams_to_score_yes': 'Yes: 2.793',
#                                          'field': 'BOTH TEAMS TO SCORE PINNACLE',
#                                          'league_name': 'Greece Super League 1',
#                                          'team_1': 'Lamia',
#                                          'team_2': 'PAOK'}}
#
#
# def write_to_json(filename, data_dictionary):
#     new_dictionary = {}
#     f = open(filename, 'w')
#     f.write(json.dumps(data_dictionary))
#     pprint(f)
#     # for key, value in data_dictionary.items():
#     #     new_key = int(key)
#     #     new_value = value
#     #     new_dictionary[new_key] = new_value
#     # f.write(json.dumps(new_dictionary))
#     f.close()
#
#
# # ΔΕΝ ΧΡΕΙΑΖΕΣΑΙ INT ΑΠΛΩΣ ΣΒΗΝΕ ΓΡΑΦΕ..
#
# # φορτώνεις το JSON..
# with open('bet_over_no_live_opap.json') as f:
#     dictionary_bet_over_opap = json.load(f)
#     pprint(dictionary_bet_over_opap)
#     f.close()
#
# # Σβήνεις το JSON..
# with open("bet_over_no_live_opap.json", "w") as f:
#     empty = json.dumps({"": ""})
#     f.write(empty)
#     pprint(empty)
#
#
# # Ξανα γράφεις το JSON..
# def write_to_json2(filename, data_dictionary):
#     new_dictionary = {}
#     f = open(filename, 'w')
#     f.write(json.dumps(data_dictionary))
#     pprint(f)
#     f.close()


# write_to_json2("bet_over_no_live_opap.json", both_teams_to_score_pinnacle)
# write_to_json("bet_over_no_live_opap.json", both_teams_to_score_pinnacle)

# def write_to_json(filename, data):
#     f = open(filename, "w")
#     data2 = json.dumps(data)
#     print(data2)
#     # data3 = f.write(data2)
#     # print(data3)
#     f.close()
#
#

    # pprint(dictionary_bet_over_opap)
    # for key, value in dictionary_bet_over_opap.items():
    #     new_key = int(key)
    #     new_value = value
    #     new_dict_opap[new_key] = new_value




# with open(r'bet_under_no_live_opap.json') as f:
#     dictionary_bet_over_pinnacle = json.load(f)
#     for key, value in dictionary_bet_over_pinnacle.items():
#         new_key = int(key)
#         new_value = value
#         new_dict_pinnacle[new_key] = new_value
#     f.close()

# pprint(new_dict_opap)
# pprint(new_dict_pinnacle)

# data = {}


