# from time import sleep
# import time
# from check_teams_dates_leagues import live_match_check
# from runner import stake
#
# stake = stake()
#
#
# def stake_per_bet(total_bet, book_maker_odd1, book_maker_odd2):
#     if total_bet > 0 and book_maker_odd1 and book_maker_odd2:
#         combined_market_margin = ((1 / book_maker_odd1) * 100 + (1 / book_maker_odd2) * 100)
#         bookmakers_a_stake = (total_bet * ((1 / book_maker_odd1) * 100) / combined_market_margin)
#         bookmakers_b_stake = (total_bet * ((1 / book_maker_odd2) * 100) / combined_market_margin)
#         return bookmakers_a_stake, bookmakers_b_stake
#
#
# # This is For Total OVER UNDER ONLY..
# # Over Under Αυτά είναι Dictionaries αυστηρά Key Argument.
# def check_for_over_under_arbs(over, under): # ΒΑΛΕ ΔΥΟ ΜΕΤΑΒΛΗΤΕΣ
#     from pprint import pprint
#     from stakes_processor import stake_arbs_final_output
#     key_position_over_for_delete = set()
#     key_position_under_for_delete = set()
#     try:
#         for position_over, dictionary_over in over.items():
#             for position_under, dictionary_under in under.items():
#                 try:
#                     if live_match_check(dictionary_1=dictionary_over, dictionary_2=dictionary_under):
#                         new_dict_overs = {}
#                         new_dict_unders = {}
#                         key_position_over_for_delete.add(position_over)
#                         key_position_under_for_delete.add(position_under)
#                         for key_over, value_over in dictionary_over.items():
#                             # ΑΝ τα Dictionaries έρθουν ανάποδα το λάθος θα είναι εδώ.
#                             if "Total_Over" in key_over:
#                                 new_dict_overs[key_over] = value_over
#                         for key_under, value_under in dictionary_under.items():
#                             if "Total_Under" in key_under:
#                                 new_dict_unders[key_under] = value_under
#                         # ΕΔΩ ΕΛΕΓΧΕΙΣ ΑΝ ΥΠΑΡΧΕΙ ARB ΕΠΙ ΤΩΝ ΝΕΩΝ προσωρινών DICTIONARIES
#                         for type_of_bet_over, price_of_bet_over in new_dict_overs.items():
#                             odd_bet_over = float(price_of_bet_over)
#                             for type_of_bet_under, price_of_bet_under in new_dict_unders.items():
#                                 odd_bet_under = float(price_of_bet_under)
#                                 if float(type_of_bet_over.split("_")[2]) <= float(type_of_bet_under.split("_")[2]):
#                                     if ((1 / odd_bet_over) * 100 + (1 / odd_bet_under) * 100) < 100:
#                                         arb = 100 - ((1 / odd_bet_over) * 100 + (1 / odd_bet_under) * 100)  # To Arb Βγαίνει σε %.
#                                         money_per_bet = stake_arbs_final_output(total_bet=stake, book_maker_odd1=odd_bet_over,
#                                                                                 book_maker_odd2=odd_bet_under)
#                                         if float(type_of_bet_over.split("_")[2]) < float(type_of_bet_under.split("_")[2]):
#                                             print('THIS IS MIDDLE', '\n')
#                                         print(f"'{dictionary_under['team_1']}' Vs '{dictionary_over['team_2']}' "
#                                               # f":{dictionary_under['live_minute']} Winnings: ", float("{:.2f}".format(arb)), "%")
#                                               f"Winnings:", float("{:.2f}".format(arb)), "%")
#                                         print(f"bet {float('{:.2f}'.format(money_per_bet[0]))} at "
#                                               f"{str(type_of_bet_over.split('_')[0])}_{str(type_of_bet_over.split('_')[1])} "
#                                               f"{float(type_of_bet_over.split('_')[2])/100}, '{price_of_bet_over}' "
#                                               f"{dictionary_over['field'].split(' ')[3]} Link : "
#                                               f"{dictionary_over['Match_Link']}")
#                                         print(f"bet {float('{:.2f}'.format(money_per_bet[1]))} at "
#                                               f"{str(type_of_bet_under.split('_')[0])}_{str(type_of_bet_under.split('_')[1])} "
#                                               f"{float(type_of_bet_under.split('_')[2])/100}, '{price_of_bet_under}' "
#                                               f"{dictionary_under['field'].split(' ')[3]} Link : "
#                                               f"{dictionary_under['Match_Link']}", '\n')
#                 except KeyError:
#                     pass
#                     # print("Key Error Problem in : 'check_for_over_under_arbs' in 'arb_finder' module")
#
#     except RuntimeError:
#         print("Runtime Error")
#
#         # ΣΒΗΝΕΙΣ ΤΑ DICTIONARIES ΠΟΥ ΕΧΕΙΣ ΕΞΕΤΑΣΕΙ ΜΕΧΡΙ Τωρα..
#     for key_for_deleting in key_position_over_for_delete:
#         # pass
#         # over.pop(key_for_deleting, None)
#         del over[key_for_deleting]
#         # pprint(over[key_for_deleting])
#     # pprint(over)
#     for key_for_deleting in key_position_under_for_delete:
#         # pass
#         # under.pop(key_for_deleting, None)
#         del under[key_for_deleting]
#         # pprint(under[key_for_deleting])
#     # pprint(under)
#     # print(type(stake))
#
#
# def check_for_team_over_under_arbs(over, under): # ΒΑΛΕ ΔΥΟ ΜΕΤΑΒΛΗΤΕΣ
#     from pprint import pprint
#     final_team_over_under_output = []
#     from stakes_processor import stake_arbs_final_output
#     key_position_over_for_delete = set()
#     key_position_under_for_delete = set()
#     away_bet = False
#     try:
#         for position_over, dictionary_over in over.items():
#             for position_under, dictionary_under in under.items():
#                 try:
#                     if live_match_check(dictionary_1=dictionary_over, dictionary_2=dictionary_under):
#                         new_dict_overs = {}
#                         new_dict_unders = {}
#                         key_position_over_for_delete.add(position_over)
#                         key_position_under_for_delete.add(position_under)
#                         for key_over, value_over in dictionary_over.items():
#                             # ΑΝ τα Dictionaries έρθουν ανάποδα το λάθος θα είναι εδώ.
#                             if "team_home_over" in key_over:
#                                 new_dict_overs[key_over] = value_over
#                         for key_under, value_under in dictionary_under.items():
#                             if "team_home_under" in key_under:
#                                 new_dict_unders[key_under] = value_under
#                         for key_over, value_over in dictionary_over.items():
#                             # ΑΝ τα Dictionaries έρθουν ανάποδα το λάθος θα είναι εδώ.
#                             if "team_away_over" in key_over:
#                                 new_dict_overs[key_over] = value_over
#                                 away_bet = True
#                         for key_under, value_under in dictionary_under.items():
#                             if "team_away_under" in key_under:
#                                 new_dict_unders[key_under] = value_under
#                         # ΕΔΩ ΕΛΕΓΧΕΙΣ ΑΝ ΥΠΑΡΧΕΙ ARB ΕΠΙ ΤΩΝ ΝΕΩΝ προσωρινών DICTIONARIES
#                         # Αυτά είναι τα Team Bet Overs και Unders..
#                         for type_of_bet_over, price_of_bet_over in new_dict_overs.items():
#                             odd_bet_over = float(price_of_bet_over)
#                             for type_of_bet_under, price_of_bet_under in new_dict_unders.items():
#                                 odd_bet_under = float(price_of_bet_under)
#                                 if float(type_of_bet_over.split("_")[3]) <= float(type_of_bet_under.split("_")[3]):
#                                     if ((1 / odd_bet_over) * 100 + (1 / odd_bet_under) * 100) < 100:
#                                         arb = 100 - ((1 / odd_bet_over) * 100 + (1 / odd_bet_under) * 100)  # To Arb Βγαίνει σε %.
#                                         money_per_bet = stake_arbs_final_output(total_bet=stake, book_maker_odd1=odd_bet_over,
#                                                                                 book_maker_odd2=odd_bet_under)
#                                         if float(type_of_bet_over.split("_")[3]) < float(type_of_bet_under.split("_")[3]):
#                                             print('THIS IS MIDDLE')
#                                         print(f"'{dictionary_under['team_1']}' Vs "
#                                               f"'{dictionary_over['team_2']}' "
#                                               # f"Live :{dictionary_under['live_minute']}.  Winnings: ",
#                                               f"Winnings:",
#                                               float("{:.2f}".format(arb)), "%")
#
#                                         if not away_bet:
#                                             print(f"bet {float('{:.2f}'.format(money_per_bet[0]))} at "
#                                                   f"{type_of_bet_over.split('_')[0]}_{type_of_bet_over.split('_')[1]}_{type_of_bet_over.split('_')[2]} "
#                                                   f"{float(type_of_bet_over.split('_')[3])/100}, '{price_of_bet_over}', '{dictionary_over['team_1']}' "
#                                                   f"{dictionary_over['field'].split(' ')[4]} "
#                                                   f"Link : {dictionary_over['Match_Link']}")
#                                             print(f"bet {float('{:.2f}'.format(money_per_bet[1]))} at "
#                                                   f"{type_of_bet_under.split('_')[0]}_{type_of_bet_under.split('_')[1]}_{type_of_bet_under.split('_')[2]} "
#                                                   f"{float(type_of_bet_under.split('_')[3])/100}, '{price_of_bet_under}', '{dictionary_under['team_1']}' "
#                                                   f"{dictionary_under['field'].split(' ')[4]} "
#                                                   f"Link : {dictionary_under['Match_Link']}", "\n")
#                                         elif away_bet:
#                                             print(
#                                                 f"bet {float('{:.2f}'.format(money_per_bet[0]))} at "
#                                                 f"{type_of_bet_over.split('_')[0]}_{type_of_bet_over.split('_')[1]}_{type_of_bet_over.split('_')[2]} "
#                                                 f"{float(type_of_bet_over.split('_')[3])/100}, '{price_of_bet_over}', '{dictionary_over['team_2']}' "
#                                                 f"{dictionary_over['field'].split(' ')[4]} "
#                                                 f"Link : {dictionary_over['Match_Link']}")
#                                             print(
#                                                 f"bet {float('{:.2f}'.format(money_per_bet[1]))} at "
#                                                 f"{type_of_bet_under.split('_')[0]}_{type_of_bet_under.split('_')[1]}_{type_of_bet_under.split('_')[2]} "
#                                                 f"{float(type_of_bet_under.split('_')[3])/100}, '{price_of_bet_under}', '{dictionary_under['team_2']}' "
#                                                 f"{dictionary_under['field'].split(' ')[4]} "
#                                                 f"Link : {dictionary_under['Match_Link']}", "\n")
#                 except KeyError:
#                     pass
#                     # print("Key Error in 'check_for_team_over_under_arbs' in 'arb_finder' module")
#     except RuntimeError:
#         print("Runtime Error")
#     # ΣΒΗΝΕΙΣ ΤΑ DICTIONARIES ΠΟΥ ΕΧΕΙΣ ΕΞΕΤΑΣΕΙ ΜΕΧΡΙ ΤΩΡΑ..
#     for key_for_deleting in key_position_over_for_delete:
#         # pass
#         # over.pop(key_for_deleting, None)
#         del over[key_for_deleting]
#     # pprint(over)
#     for key_for_deleting in key_position_under_for_delete:
#         # pass
#         # under.pop(key_for_deleting, None)
#         del under[key_for_deleting]
#     # pprint(under)
#
#
# # Αυστηρά Μόνο Handicap_3_way VS Handicap_3_way Εδώ.
# def check_for_3_way_handicap_arbs(handicap_3_way_dictionary_1, handicap_3_way_dictionary_2): # ΒΑΛΕ ΔΥΟ ΜΕΤΑΒΛΗΤΕΣ
#     from pprint import pprint
#     from stakes_processor import stake_arbs_final_output
#     key_position_handicap_3_way_dictionary_1_for_delete = set()
#     key_position_handicap_3_way_dictionary_2_for_delete = set()
#     try:
#         for position_3_way_handicap_1, dictionary_3_way_handicap_1 in handicap_3_way_dictionary_1.items():
#             for position_3_way_handicap_2, dictionary_3_way_handicap_2 in handicap_3_way_dictionary_2.items():
#                 try:
#                     if live_match_check(dictionary_1=dictionary_3_way_handicap_1, dictionary_2=dictionary_3_way_handicap_2):
#                         # Απο εδώ και κάτω κοίτα το handicap του ενός να είναι ανάποδο με το handicap του άλλου..
#                         # new_dict_handicaps_1 = {}
#                         # new_dict_handicaps_2 = {}
#                         key_position_handicap_3_way_dictionary_1_for_delete.add(position_3_way_handicap_1)
#                         key_position_handicap_3_way_dictionary_2_for_delete.add(position_3_way_handicap_2)
#                         # Ο Τύπος του Handicap..
#
#                         handicap_dictionary1 = dictionary_3_way_handicap_1['handicap_3way_label']
#                         handicap_dictionary2 = dictionary_3_way_handicap_2['handicap_3way_label']
#
#                         # Το Handicap_Number Home και Away του Dictionary 1
#                         handicap_team_home_goals_number_dictionary_1 = \
#                             float(handicap_dictionary1[handicap_dictionary1.index(" "):handicap_dictionary1.index(":")])
#                         handicap_team_away_goals_number_dictionary_1 = \
#                             float(handicap_dictionary1[handicap_dictionary1.index(":") + 1:])
#                         # Το Handicap_Number Home και Away του Dictionary 2
#                         handicap_team_home_goals_number_dictionary_2 = \
#                             float(handicap_dictionary2[handicap_dictionary2.index(" "):handicap_dictionary2.index(":")])
#                         handicap_team_away_goals_number_dictionary_2 = float(handicap_dictionary2[handicap_dictionary2.index(":") + 1:])
#
#                         team_1_dictionary_1_handicap_bet_price = float(dictionary_3_way_handicap_1['handicap_3way_team_1_price'])
#                         team_2_dictionary_1_handicap_bet_price = float(dictionary_3_way_handicap_1['handicap_3way_team_2_price'])
#                         team_1_dictionary_2_handicap_bet_price = float(dictionary_3_way_handicap_2['handicap_3way_team_1_price'])
#                         team_2_dictionary_2_handicap_bet_price = float(dictionary_3_way_handicap_2['handicap_3way_team_2_price'])
#                         # For handicap_number 1 dictionary 1 handicap_number 2 dictionary 2.
#                         if handicap_team_home_goals_number_dictionary_1 + handicap_team_away_goals_number_dictionary_2 >= 0.5:
#                             if ((1/team_1_dictionary_1_handicap_bet_price) * 100 + (1/team_2_dictionary_2_handicap_bet_price) * 100) < 100:
#                                 arb = 100 - ((1/team_1_dictionary_1_handicap_bet_price) * 100 + (1/team_2_dictionary_2_handicap_bet_price) * 100)
#                                 money_per_bet = stake_per_bet(total_bet=stake, book_maker_odd1=team_1_dictionary_1_handicap_bet_price,
#                                                               book_maker_odd2=team_2_dictionary_2_handicap_bet_price)
#                                 if handicap_team_home_goals_number_dictionary_1 * handicap_team_away_goals_number_dictionary_2 > 0:
#                                     print("This is Middle")
#                                 print(f"'{dictionary_3_way_handicap_1['team_1']}' Vs "
#                                       f"'{dictionary_3_way_handicap_2['team_2']}' "
#                                       f"Winnings:",
#                                       float("{:.2f}".format(arb)), "%")
#                                 print(
#                                     f"bet {float('{:.2f}'.format(money_per_bet[0]))} at "
#                                     f"{dictionary_3_way_handicap_1['handicap_3way_label']}, '{dictionary_3_way_handicap_1['team_1']}', "
#                                     f"'{team_1_dictionary_1_handicap_bet_price}', "
#                                     f"{dictionary_3_way_handicap_1['field'].split(' ')[3]} "
#                                     f"Link : {dictionary_3_way_handicap_1['Match_Link']}")
#                                 print(
#                                     f"bet {float('{:.2f}'.format(money_per_bet[1]))} at "
#                                     f"{dictionary_3_way_handicap_2['handicap_3way_label']}, '{dictionary_3_way_handicap_2['team_2']}', "
#                                     f"'{team_2_dictionary_2_handicap_bet_price}', "
#                                     f"{dictionary_3_way_handicap_2['field'].split(' ')[3]} "
#                                     f"Link : {dictionary_3_way_handicap_2['Match_Link']}", '\n')
#                         elif handicap_team_home_goals_number_dictionary_1 == 0.5 and handicap_team_away_goals_number_dictionary_2 == -0.5:
#                             if ((1 / team_1_dictionary_1_handicap_bet_price) * 100 + (1 / team_2_dictionary_2_handicap_bet_price) * 100) < 100:
#                                 arb = 100 - ((1 / team_1_dictionary_1_handicap_bet_price) * 100 + (1 / team_2_dictionary_2_handicap_bet_price) * 100)
#                                 money_per_bet = stake_arbs_final_output(total_bet=stake, book_maker_odd1=team_1_dictionary_1_handicap_bet_price,
#                                                                         book_maker_odd2=team_2_dictionary_2_handicap_bet_price)
#                                 print(f"'{dictionary_3_way_handicap_1['team_1']}' Vs "
#                                       f"'{dictionary_3_way_handicap_2['team_2']}' "
#                                       f"Winnings:",
#                                       float("{:.2f}".format(arb)), "%")
#                                 print(
#                                     f"bet {float('{:.2f}'.format(money_per_bet[0]))} at "
#                                     f"{dictionary_3_way_handicap_1['handicap_3way_label']}, '{dictionary_3_way_handicap_1['team_1']}', "
#                                     f"'{team_1_dictionary_1_handicap_bet_price}', "
#                                     f"{dictionary_3_way_handicap_1['field'].split(' ')[3]} "
#                                     f"Link : {dictionary_3_way_handicap_1['Match_Link']}")
#                                 print(
#                                     f"bet {float('{:.2f}'.format(money_per_bet[1]))} at "
#                                     f"{dictionary_3_way_handicap_2['handicap_3way_label']}, '{dictionary_3_way_handicap_2['team_2']}', "
#                                     f"'{team_2_dictionary_2_handicap_bet_price}', "
#                                     f"{dictionary_3_way_handicap_2['field'].split(' ')[3]} "
#                                     f"Ling : {dictionary_3_way_handicap_2['Match_Link']}", '\n')
#                         elif handicap_team_home_goals_number_dictionary_1 == -0.5 and handicap_team_away_goals_number_dictionary_2 == 0.5:
#                             if ((1 / team_1_dictionary_1_handicap_bet_price) * 100 + (1 / team_2_dictionary_2_handicap_bet_price) * 100) < 100:
#                                 arb = 100 - ((1 / team_1_dictionary_1_handicap_bet_price) * 100 + (1 / team_2_dictionary_2_handicap_bet_price) * 100)
#                                 money_per_bet = stake_arbs_final_output(total_bet=stake, book_maker_odd1=team_1_dictionary_1_handicap_bet_price,
#                                                                         book_maker_odd2=team_2_dictionary_2_handicap_bet_price)
#                                 print(f"'{dictionary_3_way_handicap_1['team_1']}' Vs "
#                                       f"'{dictionary_3_way_handicap_2['team_2']}' "
#                                       f"Winnings:",
#                                       float("{:.2f}".format(arb)), "%")
#                                 print(
#                                     f"bet {float('{:.2f}'.format(money_per_bet[0]))} at "
#                                     f"{dictionary_3_way_handicap_1['handicap_3way_label']}, '{dictionary_3_way_handicap_1['team_1']}', "
#                                     f"'{team_1_dictionary_1_handicap_bet_price}', "
#                                     f"{dictionary_3_way_handicap_1['field'].split(' ')[3]} "
#                                     f"Link : {dictionary_3_way_handicap_1['Match_Link']}")
#                                 print(
#                                     f"bet {float('{:.2f}'.format(money_per_bet[1]))} at "
#                                     f"{dictionary_3_way_handicap_2['handicap_3way_label']}, '{dictionary_3_way_handicap_2['team_2']}', "
#                                     f"'{team_2_dictionary_2_handicap_bet_price}', "
#                                     f"{dictionary_3_way_handicap_2['field'].split(' ')[3]} "
#                                     f"Link : {dictionary_3_way_handicap_2['Match_Link']}", '\n')
#                         # For handicap_number 2 dictionary 1 handicap_number 1 dictionary 2.
#                         if handicap_team_away_goals_number_dictionary_1 + handicap_team_home_goals_number_dictionary_2 >= 0.5:
#                             if ((1/team_2_dictionary_1_handicap_bet_price) * 100 + (1/team_1_dictionary_2_handicap_bet_price) * 100) < 100:
#                                 arb = 100 - ((1/team_2_dictionary_1_handicap_bet_price) * 100 + (1/team_1_dictionary_2_handicap_bet_price) * 100)
#                                 money_per_bet = stake_per_bet(total_bet=stake, book_maker_odd1=team_2_dictionary_1_handicap_bet_price,
#                                                               book_maker_odd2=team_1_dictionary_2_handicap_bet_price)
#                                 if handicap_team_away_goals_number_dictionary_1 * handicap_team_home_goals_number_dictionary_2 > 0:
#                                     print("This is Middle")
#                                 print(f"'{dictionary_3_way_handicap_1['team_1']}' Vs "
#                                       f"'{dictionary_3_way_handicap_2['team_2']}' "
#                                       f"Winnings: ",
#                                       float("{:.2f}".format(arb)), "%")
#                                 print(
#                                     f"bet {float('{:.2f}'.format(money_per_bet[0]))} at "
#                                     f"{dictionary_3_way_handicap_1['handicap_3way_label']}, {dictionary_3_way_handicap_1['team_2']}, "
#                                     f"{team_2_dictionary_1_handicap_bet_price}, "
#                                     f"{dictionary_3_way_handicap_1['field'].split(' ')[3]} "
#                                     f"Link : {dictionary_3_way_handicap_1['Match_Link']}")
#                                 print(
#                                     f"bet {float('{:.2f}'.format(money_per_bet[1]))} at "
#                                     f"{dictionary_3_way_handicap_2['handicap_3way_label']}, '{dictionary_3_way_handicap_2['team_1']}', "
#                                     f"{team_1_dictionary_2_handicap_bet_price}, "
#                                     f"{dictionary_3_way_handicap_2['field'].split(' ')[3]} "
#                                     f"Link : {dictionary_3_way_handicap_2['Match_Link']}".replace("(", "").replace(")", ""), '\n')
#
#                         elif handicap_team_away_goals_number_dictionary_1 == 0.5 and handicap_team_home_goals_number_dictionary_2 == -0.5:
#                             if ((1 / team_2_dictionary_1_handicap_bet_price) * 100 + (1 / team_1_dictionary_2_handicap_bet_price) * 100) < 100:
#                                 arb = 100 - ((1 / team_2_dictionary_1_handicap_bet_price) * 100 + (1 / team_1_dictionary_2_handicap_bet_price) * 100)
#                                 money_per_bet = stake_arbs_final_output(total_bet=stake, book_maker_odd1=team_2_dictionary_1_handicap_bet_price,
#                                                                         book_maker_odd2=team_1_dictionary_2_handicap_bet_price)
#                                 print(f"'{dictionary_3_way_handicap_1['team_1']}' Vs "
#                                       f"'{dictionary_3_way_handicap_2['team_2']}' "
#                                       f"Winnings:",
#                                       float("{:.2f}".format(arb)), "%")
#                                 print(
#                                     f"bet {float('{:.2f}'.format(money_per_bet[0]))} at "
#                                     f"{dictionary_3_way_handicap_1['handicap_3way_label']}, '{dictionary_3_way_handicap_1['team_2']}', "
#                                     f"'{team_2_dictionary_1_handicap_bet_price}', "
#                                     f"{dictionary_3_way_handicap_1['field'].split(' ')[3]} "
#                                     f"Link : {dictionary_3_way_handicap_1['Match_Link']}")
#                                 print(
#                                     f"bet {float('{:.2f}'.format(money_per_bet[1]))} at "
#                                     f"{dictionary_3_way_handicap_2['handicap_3way_label']}, '{dictionary_3_way_handicap_2['team_1']}', "
#                                     f"'{team_1_dictionary_2_handicap_bet_price}', "
#                                     f"{dictionary_3_way_handicap_2['field'].split(' ')[3]} "
#                                     f"Link : {dictionary_3_way_handicap_2['Match_Link']}" '\n')
#
#                         elif handicap_team_away_goals_number_dictionary_1 == -0.5 and handicap_team_home_goals_number_dictionary_2 == 0.5:
#                             if ((1 / team_2_dictionary_1_handicap_bet_price) * 100 + (1 / team_1_dictionary_2_handicap_bet_price) * 100) < 100:
#                                 arb = 100 - ((1 / team_2_dictionary_1_handicap_bet_price) * 100 + (1 / team_1_dictionary_2_handicap_bet_price) * 100)
#                                 money_per_bet = stake_arbs_final_output(total_bet=stake, book_maker_odd1=team_2_dictionary_1_handicap_bet_price,
#                                                                         book_maker_odd2=team_1_dictionary_2_handicap_bet_price)
#                                 print(f"'{dictionary_3_way_handicap_1['team_1']}' Vs "
#                                       f"'{dictionary_3_way_handicap_2['team_2']}' "
#                                       f"Winnings:",
#                                       float("{:.2f}".format(arb)), "%")
#                                 print(
#                                     f"bet {float('{:.2f}'.format(money_per_bet[0]))} at "
#                                     f"{dictionary_3_way_handicap_1['handicap_3way_label']}, '{dictionary_3_way_handicap_1['team_2']}', "
#                                     f"'{team_2_dictionary_1_handicap_bet_price}', "
#                                     f"{dictionary_3_way_handicap_1['field'].split(' ')[3]} "
#                                     f"Link : {dictionary_3_way_handicap_1['Match_Link']}")
#                                 print(
#                                     f"bet {float('{:.2f}'.format(money_per_bet[1]))} at "
#                                     f"{dictionary_3_way_handicap_2['handicap_3way_label']}, '{dictionary_3_way_handicap_2['team_1']}', "
#                                     f"'{team_1_dictionary_2_handicap_bet_price}', "
#                                     f"{dictionary_3_way_handicap_2['field'].split(' ')[3]} "
#                                     f"Link : {dictionary_3_way_handicap_2['Match_Link']}" '\n')
#                 except KeyError:
#                     pass
#                     # print('Key Error in "check_for_3_way_handicap_arbs" in "arb_finder" module')
#
#     except RuntimeError:
#         print("Runtime Error")
#
#     # ΣΒΗΝΕΙΣ ΤΑ DICTIONARIES ΠΟΥ ΕΧΕΙΣ ΕΞΕΤΑΣΕΙ ΜΕΧΡΙ ΤΩΡΑ..
#     for key_for_deleting in key_position_handicap_3_way_dictionary_1_for_delete:
#         # pass
#         # handicap_3_way_dictionary_1.pop(key_for_deleting, None)
#         del handicap_3_way_dictionary_1[key_for_deleting]
#     for key_for_deleting in key_position_handicap_3_way_dictionary_2_for_delete:
#         # pass
#         # handicap_3_way_dictionary_2.pop(key_for_deleting, None)
#         del handicap_3_way_dictionary_2[key_for_deleting]
#     # pprint(handicap_3_way_dictionary_1)
#     # pprint(handicap_3_way_dictionary_2)
#
#
# # Αυστηρά πρώτα το Handicap_3_way και μετά Το Handicap_2_way..
# def check_for_3_way_handicap_vs_2_way_handicap_arbs(handicap_3_way_dictionary_1, handicap_2_way_dictionary_2): # ΒΑΛΕ ΔΥΟ ΜΕΤΑΒΛΗΤΕΣ
#     from pprint import pprint
#     from stakes_processor import stake_arbs_final_output
#     key_position_handicap_3_way_dictionary_1_for_delete = set()
#     key_position_handicap_2_way_dictionary_2_for_delete = set()
#     try:
#         for position_3_way_handicap_1, dictionary_3_way_handicap_1 in handicap_3_way_dictionary_1.items():
#             for position_2_way_handicap_2, dictionary_2_way_handicap_2 in handicap_2_way_dictionary_2.items():
#                 try:
#                     if live_match_check(dictionary_1=dictionary_3_way_handicap_1, dictionary_2=dictionary_2_way_handicap_2):
#                         # Απο εδώ και κάτω κοίτα το handicap του ενός να είναι ανάποδο με το handicap του άλλου..
#                         # new_dict_handicaps_1 = {}
#                         # new_dict_handicaps_2 = {}
#
#                         key_position_handicap_3_way_dictionary_1_for_delete.add(position_3_way_handicap_1)
#                         key_position_handicap_2_way_dictionary_2_for_delete.add(position_2_way_handicap_2)
#                         # Ο Τύπος του Handicap..
#
#                         handicap_dictionary1 = dictionary_3_way_handicap_1['handicap_3way_label']
#                         handicap_dictionary2 = dictionary_2_way_handicap_2['handicap_2way_label']
#
#                         # Το Handicap_Number Home και Away του Dictionary 1
#                         handicap_team_home_goals_number_dictionary_1 = \
#                             float(handicap_dictionary1[handicap_dictionary1.index(" "):handicap_dictionary1.index(":")])
#                         handicap_team_away_goals_number_dictionary_1 = float(handicap_dictionary1[handicap_dictionary1.index(":") + 1:])
#                         # Το Handicap_Number Home και Away του Dictionary 2
#                         handicap_team_home_goals_number_dictionary_2 = \
#                             float(handicap_dictionary2[handicap_dictionary2.index(" "):handicap_dictionary2.index(":")])
#                         handicap_team_away_goals_number_dictionary_2 = float(handicap_dictionary2[handicap_dictionary2.index(":") + 1:])
#
#                         team_1_dictionary_1_handicap_bet_price = float(dictionary_3_way_handicap_1['handicap_3way_team_1_price'])
#                         team_2_dictionary_1_handicap_bet_price = float(dictionary_3_way_handicap_1['handicap_3way_team_2_price'])
#
#                         # For handicap_number 1 dictionary 1 handicap_number 2 dictionary 2.
#                         if dictionary_2_way_handicap_2['handicap_2way_team_2_price'] != ("0" and 0):
#                             team_2_dictionary_2_handicap_bet_price = float(dictionary_2_way_handicap_2['handicap_2way_team_2_price'])
#                             if handicap_team_home_goals_number_dictionary_1 + handicap_team_away_goals_number_dictionary_2 >= 0.5:
#                                 if ((1/team_1_dictionary_1_handicap_bet_price) * 100 + (1/team_2_dictionary_2_handicap_bet_price) * 100) < 100:
#                                     arb = 100 - ((1/team_1_dictionary_1_handicap_bet_price) * 100 + (1/team_2_dictionary_2_handicap_bet_price) * 100)
#                                     money_per_bet = stake_per_bet(total_bet=stake, book_maker_odd1=team_1_dictionary_1_handicap_bet_price,
#                                                                   book_maker_odd2=team_2_dictionary_2_handicap_bet_price)
#                                     if handicap_team_home_goals_number_dictionary_1 * handicap_team_away_goals_number_dictionary_2 > 0:
#                                         print("This is Middle")
#                                     print(f"'{dictionary_3_way_handicap_1['team_1']}' Vs "
#                                           f"'{dictionary_2_way_handicap_2['team_2']}' "
#                                           f"Winnings:",
#                                           float("{:.2f}".format(arb)), "%")
#                                     print(
#                                         f"bet {float('{:.2f}'.format(money_per_bet[0]))} at {dictionary_3_way_handicap_1['handicap_3way_label']}, "
#                                         f"'{dictionary_3_way_handicap_1['team_1']}', '{team_1_dictionary_1_handicap_bet_price}', "
#                                         f"{dictionary_3_way_handicap_1['field'].split(' ')[3]} "
#                                         f"Link : {dictionary_3_way_handicap_1['Match_Link']}")
#                                     print(
#                                         f"bet {float('{:.2f}'.format(money_per_bet[1]))} at "
#                                         f"{dictionary_2_way_handicap_2['handicap_2way_label']}, '{dictionary_2_way_handicap_2['team_2']}', "
#                                         f"'{team_2_dictionary_2_handicap_bet_price}', "
#                                         f"{dictionary_2_way_handicap_2['field'].split(' ')[3]} "
#                                         f"Ling : {dictionary_2_way_handicap_2['Match_Link']}", '\n')
#                             elif handicap_team_home_goals_number_dictionary_1 == 0.5 and handicap_team_away_goals_number_dictionary_2 == -0.5:
#                                 if ((1 / team_1_dictionary_1_handicap_bet_price) * 100 + (1 / team_2_dictionary_2_handicap_bet_price) * 100) < 100:
#                                     arb = 100 - ((1 / team_1_dictionary_1_handicap_bet_price) * 100 + (1 / team_2_dictionary_2_handicap_bet_price) * 100)
#                                     money_per_bet = stake_arbs_final_output(total_bet=stake, book_maker_odd1=team_1_dictionary_1_handicap_bet_price,
#                                                                             book_maker_odd2=team_2_dictionary_2_handicap_bet_price)
#                                     print(f"'{dictionary_3_way_handicap_1['team_1']}' Vs "
#                                           f"'{dictionary_2_way_handicap_2['team_2']}' "
#                                           f"Winnings:",
#                                           float("{:.2f}".format(arb)), "%")
#                                     print(
#                                         f"bet {float('{:.2f}'.format(money_per_bet[0]))} at "
#                                         f"{dictionary_3_way_handicap_1['handicap_3way_label']}, '{dictionary_3_way_handicap_1['team_1']}', "
#                                         f"'{team_1_dictionary_1_handicap_bet_price}', "
#                                         f"{dictionary_3_way_handicap_1['field'].split(' ')[3]} "
#                                         f"Link : {dictionary_3_way_handicap_1['Match_Link']}")
#                                     print(
#                                         f"bet {float('{:.2f}'.format(money_per_bet[1]))} at "
#                                         f"{dictionary_2_way_handicap_2['handicap_2way_label']}, '{dictionary_2_way_handicap_2['team_2']}', "
#                                         f"'{team_2_dictionary_2_handicap_bet_price}', "
#                                         f"{dictionary_2_way_handicap_2['field'].split(' ')[3]} "
#                                         f"Link : {dictionary_2_way_handicap_2['Match_Link']}", '\n')
#                             elif handicap_team_home_goals_number_dictionary_1 == -0.5 and handicap_team_away_goals_number_dictionary_2 == 0.5:
#                                 if ((1 / team_1_dictionary_1_handicap_bet_price) * 100 + (1 / team_2_dictionary_2_handicap_bet_price) * 100) < 100:
#                                     arb = 100 - ((1 / team_1_dictionary_1_handicap_bet_price) * 100 + (1 / team_2_dictionary_2_handicap_bet_price) * 100)
#                                     money_per_bet = stake_arbs_final_output(total_bet=stake, book_maker_odd1=team_1_dictionary_1_handicap_bet_price,
#                                                                             book_maker_odd2=team_2_dictionary_2_handicap_bet_price)
#                                     print(f"'{dictionary_3_way_handicap_1['team_1']}' Vs "
#                                           f"'{dictionary_2_way_handicap_2['team_2']}' "
#                                           f"Winnings:",
#                                           float("{:.2f}".format(arb)), "%")
#                                     print(
#                                         f"bet {float('{:.2f}'.format(money_per_bet[0]))} at "
#                                         f"{dictionary_3_way_handicap_1['handicap_3way_label']}, '{dictionary_3_way_handicap_1['team_1']}', "
#                                         f"'{team_1_dictionary_1_handicap_bet_price}', "
#                                         f"{dictionary_3_way_handicap_1['field'].split(' ')[3]} "
#                                         f"Link : {dictionary_3_way_handicap_1['Match_Link']}")
#                                     print(
#                                         f"bet {float('{:.2f}'.format(money_per_bet[1]))} at "
#                                         f"{dictionary_2_way_handicap_2['handicap_2way_label']}, '{dictionary_2_way_handicap_2['team_2']}', "
#                                         f"'{team_2_dictionary_2_handicap_bet_price}', "
#                                         f"{dictionary_2_way_handicap_2['field'].split(' ')[3]} "
#                                         f"Link : {dictionary_2_way_handicap_2['Match_Link']}", '\n')
#                         # For handicap_number 2 dictionary 1 handicap_number 1 dictionary 2.
#                         if dictionary_2_way_handicap_2['handicap_2way_team_1_price'] != ("0" and 0):
#                             team_1_dictionary_2_handicap_bet_price = float(dictionary_2_way_handicap_2['handicap_2way_team_1_price'])
#                             if handicap_team_away_goals_number_dictionary_1 + handicap_team_home_goals_number_dictionary_2 >= 0.5:
#                                 if ((1/team_2_dictionary_1_handicap_bet_price) * 100 + (1/team_1_dictionary_2_handicap_bet_price) * 100) < 100:
#                                     arb = 100 - ((1/team_2_dictionary_1_handicap_bet_price) * 100 + (1/team_1_dictionary_2_handicap_bet_price) * 100)
#                                     money_per_bet = stake_per_bet(total_bet=stake, book_maker_odd1=team_2_dictionary_1_handicap_bet_price,
#                                                                   book_maker_odd2=team_1_dictionary_2_handicap_bet_price)
#                                     if handicap_team_away_goals_number_dictionary_1 * handicap_team_home_goals_number_dictionary_2 > 0:
#                                         print("This is Middle")
#                                     print(f"'{dictionary_3_way_handicap_1['team_1']}' Vs "
#                                           f"'{dictionary_2_way_handicap_2['team_2']}' "
#                                           f"Winnings:",
#                                           float("{:.2f}".format(arb)), "%")
#                                     print(
#                                         f"bet {float('{:.2f}'.format(money_per_bet[0]))} at {dictionary_3_way_handicap_1['handicap_3way_label']}, "
#                                         f"'{dictionary_3_way_handicap_1['team_2']}', '{team_2_dictionary_1_handicap_bet_price}', "
#                                         f"{dictionary_3_way_handicap_1['field'].split(' ')[3]} "
#                                         f"Link : {dictionary_3_way_handicap_1['Match_Link']}")
#                                     print(
#                                         f"bet {float('{:.2f}'.format(money_per_bet[1]))} at "
#                                         f"{dictionary_2_way_handicap_2['handicap_2way_label']}, '{dictionary_2_way_handicap_2['team_1']}', "
#                                         f"'{team_1_dictionary_2_handicap_bet_price}', "
#                                         f"{dictionary_2_way_handicap_2['field'].split(' ')[3]} "
#                                         f"Link : {dictionary_2_way_handicap_2['Match_Link']}", '\n')
#
#                             elif handicap_team_away_goals_number_dictionary_1 == 0.5 and handicap_team_home_goals_number_dictionary_2 == -0.5:
#                                 if ((1 / team_2_dictionary_1_handicap_bet_price) * 100 + (1 / team_1_dictionary_2_handicap_bet_price) * 100) < 100:
#                                     arb = 100 - ((1 / team_2_dictionary_1_handicap_bet_price) * 100 + (1 / team_1_dictionary_2_handicap_bet_price) * 100)
#                                     money_per_bet = stake_arbs_final_output(total_bet=stake, book_maker_odd1=team_2_dictionary_1_handicap_bet_price,
#                                                                             book_maker_odd2=team_1_dictionary_2_handicap_bet_price)
#                                     print(f"'{dictionary_3_way_handicap_1['team_1']}' Vs "
#                                           f"'{dictionary_2_way_handicap_2['team_2']}' "
#                                           f"Winnings:",
#                                           float("{:.2f}".format(arb)), "%")
#                                     print(
#                                         f"bet {float('{:.2f}'.format(money_per_bet[0]))} at "
#                                         f"{dictionary_3_way_handicap_1['handicap_3way_label']}, '{dictionary_3_way_handicap_1['team_2']}', "
#                                         f"'{team_2_dictionary_1_handicap_bet_price}', "
#                                         f"{dictionary_3_way_handicap_1['field'].split(' ')[3]} "
#                                         f"Link : {dictionary_3_way_handicap_1['Match_Link']}")
#                                     print(
#                                         f"bet {float('{:.2f}'.format(money_per_bet[1]))} at "
#                                         f"{dictionary_2_way_handicap_2['handicap_2way_label']}, '{dictionary_2_way_handicap_2['team_1']}', "
#                                         f"'{team_1_dictionary_2_handicap_bet_price}', "
#                                         f"{dictionary_2_way_handicap_2['field'].split(' ')[3]} "
#                                         f"Link : {dictionary_2_way_handicap_2['Match_Link']}", '\n')
#
#                             elif handicap_team_away_goals_number_dictionary_1 == -0.5 and handicap_team_home_goals_number_dictionary_2 == 0.5:
#                                 if ((1 / team_2_dictionary_1_handicap_bet_price) * 100 + (1 / team_1_dictionary_2_handicap_bet_price) * 100) < 100:
#                                     arb = 100 - ((1 / team_2_dictionary_1_handicap_bet_price) * 100 + (1 / team_1_dictionary_2_handicap_bet_price) * 100)
#                                     money_per_bet = stake_arbs_final_output(total_bet=stake, book_maker_odd1=team_2_dictionary_1_handicap_bet_price,
#                                                                             book_maker_odd2=team_1_dictionary_2_handicap_bet_price)
#                                     print(f"'{dictionary_3_way_handicap_1['team_1']}' Vs "
#                                           f"'{dictionary_2_way_handicap_2['team_2']}' "
#                                           f"Winnings:",
#                                           float("{:.2f}".format(arb)), "%")
#                                     print(
#                                         f"bet {float('{:.2f}'.format(money_per_bet[0]))} at "
#                                         f"{dictionary_3_way_handicap_1['handicap_3way_label']}, '{dictionary_3_way_handicap_1['team_2']}', "
#                                         f"'{team_2_dictionary_1_handicap_bet_price}', "
#                                         f"{dictionary_3_way_handicap_1['field'].split(' ')[3]} "
#                                         f"Link : {dictionary_3_way_handicap_1['Match_Link']}")
#                                     print(
#                                         f"bet {float('{:.2f}'.format(money_per_bet[1]))} at "
#                                         f"{dictionary_2_way_handicap_2['handicap_2way_label']}, '{dictionary_2_way_handicap_2['team_1']}', "
#                                         f"'{team_1_dictionary_2_handicap_bet_price}', "
#                                         f"{dictionary_2_way_handicap_2['field'].split(' ')[3]} "
#                                         f"Link : {dictionary_2_way_handicap_2['Match_Link']}", '\n')
#                 except KeyError:
#                     pass
#                     # print("There is a Key Error, In Handicap Dictionary", '\n'"In:'check_for_3_way_handicap_vs_2_way_handicap_arbs'",
#                     #       "function, in 'arb_finder.py' module" '\n')
#
#     except RuntimeError:
#         print("Runtime Error")
#
#     # ΣΒΗΝΕΙΣ ΤΑ DICTIONARIES ΠΟΥ ΕΧΕΙΣ ΕΞΕΤΑΣΕΙ ΜΕΧΡΙ ΤΩΡΑ..
#     for key_for_deleting in key_position_handicap_3_way_dictionary_1_for_delete:
#         # pass
#         # handicap_3_way_dictionary_1.pop(key_for_deleting, None)
#         del handicap_3_way_dictionary_1[key_for_deleting]
#         # pprint(handicap_3_way_dictionary_1[key_for_deleting])
#     for key_for_deleting in key_position_handicap_2_way_dictionary_2_for_delete:
#         # pass
#         # handicap_2_way_dictionary_2.pop(key_for_deleting, None)
#         del handicap_2_way_dictionary_2[key_for_deleting]
#         # pprint(handicap_2_way_dictionary_2[key_for_deleting])
#     # pprint(handicap_3_way_dictionary_1)
#     # pprint(handicap_2_way_dictionary_2)
#
#
# # Αυστηρά Πρώτα το Money_Line..
# # Εχω βάλει τεχνητο Handicap στο MoneyLine..
# def check_for_3_way_moneyline_vs_2_way_handicap_arbs(moneyline_3_way_dictionary_1, handicap_2_way_dictionary_2): # ΒΑΛΕ ΔΥΟ ΜΕΤΑΒΛΗΤΕΣ
#     from pprint import pprint
#     from stakes_processor import stake_arbs_final_output
#     key_position_moneyline_3_way_dictionary_1_for_delete = set()
#     key_position_handicap_2_way_dictionary_2_for_delete = set()
#     try:
#         for position_3_way_moneyline_1, dictionary_3_way_moneyline_1 in moneyline_3_way_dictionary_1.items():
#             for position_2_way_handicap_2, dictionary_2_way_handicap_2 in handicap_2_way_dictionary_2.items():
#                 try:
#                     if live_match_check(dictionary_1=dictionary_3_way_moneyline_1, dictionary_2=dictionary_2_way_handicap_2):
#                         # Απο εδώ και κάτω κοίτα το handicap του ενός να είναι ανάποδο με το handicap του άλλου..
#                         # new_dict_handicaps_1 = {}
#                         # new_dict_handicaps_2 = {}
#                         key_position_moneyline_3_way_dictionary_1_for_delete.add(position_3_way_moneyline_1)
#                         key_position_handicap_2_way_dictionary_2_for_delete.add(position_2_way_handicap_2)
#                         # Ο Τύπος του Handicap..
#                         # Βάζω επιτηδες ένα ψεύτικο 3_way_handicap label..
#                         handicap_dictionary1 = dictionary_3_way_moneyline_1['handicap_3way_label']
#                         handicap_dictionary2 = dictionary_2_way_handicap_2['handicap_2way_label']
#
#                         # Το Handicap_Number Home και Away του Dictionary 1
#                         handicap_team_home_goals_number_dictionary_1 = \
#                             float(handicap_dictionary1[handicap_dictionary1.index(" "):handicap_dictionary1.index(":")])
#                         handicap_team_away_goals_number_dictionary_1 = float(handicap_dictionary1[handicap_dictionary1.index(":") + 1:])
#                         # Το Handicap_Number Home και Away του Dictionary 2
#                         handicap_team_home_goals_number_dictionary_2 = \
#                             float(handicap_dictionary2[handicap_dictionary2.index(" "):handicap_dictionary2.index(":")])
#                         handicap_team_away_goals_number_dictionary_2 = float(handicap_dictionary2[handicap_dictionary2.index(":") + 1:])
#
#                         team_1_dictionary_1_moneyline_bet_price = float(dictionary_3_way_moneyline_1['team_home_odd']) # team away odd αλλαξετο..
#                         team_2_dictionary_1_moneyline_bet_price = float(dictionary_3_way_moneyline_1['team_away_odd']) # Αντί για team_1 price έχεις team_home_odd
#
#                         # Δουλεύει το function αλλά έχει εκρεμότητες.
#                         # ΠΡΕΠΕΙ ΝΑ ΠΡΟΣΘΕΣΕΙΣ ΕΝΑΝ ΠΑΡΑΓΟΝΤΑ ΑΚΟΜΑ ΤΙ ΓΙΝΕΤΑΙ ΑΝ ΕΙΝΑΙ 1-0..
#
#                         # For handicap_number 1 dictionary 1 handicap_number 2 dictionary 2.
#                         if dictionary_2_way_handicap_2['handicap_2way_team_2_price'] != ("0" and 0):
#                             team_2_dictionary_2_handicap_bet_price = float(dictionary_2_way_handicap_2['handicap_2way_team_2_price'])
#                             if handicap_team_home_goals_number_dictionary_1 + handicap_team_away_goals_number_dictionary_2 >= 0.5:
#                                 if ((1/team_1_dictionary_1_moneyline_bet_price) * 100 + (1/team_2_dictionary_2_handicap_bet_price) * 100) < 100:
#                                     arb = 100 - ((1/team_1_dictionary_1_moneyline_bet_price) * 100 + (1/team_2_dictionary_2_handicap_bet_price) * 100)
#                                     money_per_bet = stake_per_bet(total_bet=stake, book_maker_odd1=team_1_dictionary_1_moneyline_bet_price,
#                                                                   book_maker_odd2=team_2_dictionary_2_handicap_bet_price)
#                                     if handicap_team_home_goals_number_dictionary_1 * handicap_team_away_goals_number_dictionary_2 > 0:
#                                         print("This is Middle")
#                                     print(f"'{dictionary_3_way_moneyline_1['team_1']}' Vs "
#                                           f"'{dictionary_2_way_handicap_2['team_2']}' "
#                                           f"Winnings:",
#                                           float("{:.2f}".format(arb)), "%")
#                                     print(
#                                         f"bet {float('{:.2f}'.format(money_per_bet[0]))} at {dictionary_3_way_moneyline_1['field']}, "
#                                         f"'{dictionary_3_way_moneyline_1['team_1']}', '{team_1_dictionary_1_moneyline_bet_price}', "
#                                         f"{dictionary_3_way_moneyline_1['field'].split(' ')[2]} "
#                                         f"Link : {dictionary_3_way_moneyline_1['Match_Link']}")
#                                     print(
#                                         f"bet {float('{:.2f}'.format(money_per_bet[1]))} at "
#                                         f"{dictionary_2_way_handicap_2['handicap_2way_label']}, '{dictionary_2_way_handicap_2['team_2']}', "
#                                         f"'{team_2_dictionary_2_handicap_bet_price}', "
#                                         f"{dictionary_2_way_handicap_2['field'].split(' ')[3]} "
#                                         f"Link : {dictionary_2_way_handicap_2['Match_Link']}", '\n')
#
#                         # For handicap_number 2 dictionary 1 handicap_number 1 dictionary 2.
#                         if dictionary_2_way_handicap_2['handicap_2way_team_1_price'] != ("0" and 0):
#                             team_1_dictionary_2_handicap_bet_price = float(dictionary_2_way_handicap_2['handicap_2way_team_1_price'])
#                             if handicap_team_away_goals_number_dictionary_1 + handicap_team_home_goals_number_dictionary_2 >= 0.5:
#                                 if ((1/team_2_dictionary_1_moneyline_bet_price) * 100 + (1/team_1_dictionary_2_handicap_bet_price) * 100) < 100:
#                                     arb = 100 - ((1/team_2_dictionary_1_moneyline_bet_price) * 100 + (1/team_1_dictionary_2_handicap_bet_price) * 100)
#                                     money_per_bet = stake_per_bet(total_bet=stake, book_maker_odd1=team_2_dictionary_1_moneyline_bet_price,
#                                                                   book_maker_odd2=team_1_dictionary_2_handicap_bet_price)
#                                     if handicap_team_away_goals_number_dictionary_1 * handicap_team_home_goals_number_dictionary_2 > 0:
#                                         print("This is Middle")
#                                     print(f"'{dictionary_3_way_moneyline_1['team_1']}' Vs "
#                                           f"'{dictionary_2_way_handicap_2['team_2']}' "
#                                           f"Winnings:",
#                                           float("{:.2f}".format(arb)), "%")
#                                     print(
#                                         # float('{:.2f}'.format(money_per_bet[0])), dictionary_3_way_moneyline_1['handicap_3way_label'], )
#                                         f"bet {float('{:.2f}'.format(money_per_bet[0]))} at {dictionary_3_way_moneyline_1['field']}, "
#                                         f"'{dictionary_3_way_moneyline_1['team_2']}', '{team_2_dictionary_1_moneyline_bet_price}', "
#                                         f"{dictionary_3_way_moneyline_1['field'].split(' ')[2]} "
#                                         f"Link : {dictionary_3_way_moneyline_1['Match_Link']}")
#                                     print(
#                                         f"bet {float('{:.2f}'.format(money_per_bet[1]))} at "
#                                         f"{dictionary_2_way_handicap_2['handicap_2way_label']}, '{dictionary_2_way_handicap_2['team_1']}', "
#                                         f"'{team_1_dictionary_2_handicap_bet_price}', "
#                                         f"{dictionary_2_way_handicap_2['field'].split(' ')[3]} "
#                                         f"Link : {dictionary_2_way_handicap_2['Match_Link']}", '\n')
#
#                 except KeyError:
#                     pass
#                     # print("Key Error in 'check_for_3_way_moneyline_vs_2_way_handicap_arbs' in 'arb_finder' module")
#
#     except RuntimeError:
#         print("Runtime Error")
#
#     # ΣΒΗΝΕΙΣ ΤΑ DICTIONARIES ΠΟΥ ΕΧΕΙΣ ΕΞΕΤΑΣΕΙ ΜΕΧΡΙ ΤΩΡΑ..
#     for key_for_deleting in key_position_moneyline_3_way_dictionary_1_for_delete:
#         # pass
#         # moneyline_3_way_dictionary_1.pop(key_for_deleting, None)
#         del moneyline_3_way_dictionary_1[key_for_deleting]
#         # pprint(moneyline_3_way_dictionary_1[key_for_deleting])
#     for key_for_deleting in key_position_handicap_2_way_dictionary_2_for_delete:
#         # pass
#         # handicap_2_way_dictionary_2.pop(key_for_deleting, None)
#         del handicap_2_way_dictionary_2[key_for_deleting]
#         # pprint(handicap_2_way_dictionary_2[key_for_deleting])
#     # pprint(moneyline_3_way_dictionary_1)
#     # pprint(handicap_2_way_dictionary_2)
#
#
# # Αυστηρά Μόνο Handicap_3_way VS 3_way_money_line Εδώ. ΤΟ MONEY_LINE Πρωτο...
#
# def check_for_3_way_moneyline_vs_3_way_handicap_arbs(moneyline_3_way_dictionary_1, handicap_3_way_dictionary_2): # ΒΑΛΕ ΔΥΟ ΜΕΤΑΒΛΗΤΕΣ
#     from pprint import pprint
#     from stakes_processor import stake_arbs_final_output
#     key_position_handicap_3_way_dictionary_1_for_delete = set()
#     key_position_handicap_3_way_dictionary_2_for_delete = set()
#     try:
#         for position_3_way_moneyline_1, dictionary_3_way_moneyline_1 in moneyline_3_way_dictionary_1.items():
#             for position_3_way_handicap_2, dictionary_3_way_handicap_2 in handicap_3_way_dictionary_2.items():
#                 try:
#                     if live_match_check(dictionary_1=dictionary_3_way_moneyline_1, dictionary_2=dictionary_3_way_handicap_2):
#                         # Απο εδώ και κάτω κοίτα το handicap του ενός να είναι ανάποδο με το handicap του άλλου..
#                         # new_dict_handicaps_1 = {}
#                         # new_dict_handicaps_2 = {}
#                         key_position_handicap_3_way_dictionary_1_for_delete.add(position_3_way_moneyline_1)
#                         key_position_handicap_3_way_dictionary_2_for_delete.add(position_3_way_handicap_2)
#
#                         handicap_dictionary1 = dictionary_3_way_moneyline_1['handicap_3way_label'] # Βάζεις ένα τεχνητό Handicap Στο money_line.
#                         handicap_dictionary2 = dictionary_3_way_handicap_2['handicap_3way_label']
#
#                         # Το Handicap_Number Home και Away του MONEY_LINE_3_WAY_Dictionary 1
#                         money_line_handicap_team_home_goals_number_dictionary_1 = \
#                             float(handicap_dictionary1[handicap_dictionary1.index(" "):handicap_dictionary1.index(":")])
#                         money_line_handicap_team_away_goals_number_dictionary_1 = float(handicap_dictionary1[handicap_dictionary1.index(":") + 1:])
#                         # Το Handicap_Number Home και Away του Dictionary 2
#                         handicap_team_home_goals_number_dictionary_2 = \
#                             float(handicap_dictionary2[handicap_dictionary2.index(" "):handicap_dictionary2.index(":")])
#                         handicap_team_away_goals_number_dictionary_2 = float(handicap_dictionary2[handicap_dictionary2.index(":") + 1:])
#
#                         team_1_dictionary_1_money_line_3_way_bet_price = float(dictionary_3_way_moneyline_1['team_home_odd'])
#                         team_2_dictionary_1_money_line_3_way_bet_price = float(dictionary_3_way_moneyline_1['team_away_odd'])
#                         team_1_dictionary_2_handicap_bet_price = float(dictionary_3_way_handicap_2['handicap_3way_team_1_price'])
#                         team_2_dictionary_2_handicap_bet_price = float(dictionary_3_way_handicap_2['handicap_3way_team_2_price'])
#                         # For handicap_number 1 dictionary 1 handicap_number 2 dictionary 2.
#                         if money_line_handicap_team_home_goals_number_dictionary_1 + handicap_team_away_goals_number_dictionary_2 >= 0.5:
#                             if ((1/team_1_dictionary_1_money_line_3_way_bet_price) * 100 + (1/team_2_dictionary_2_handicap_bet_price) * 100) < 100:
#                                 arb = 100 - ((1/team_1_dictionary_1_money_line_3_way_bet_price) * 100 + (1/team_2_dictionary_2_handicap_bet_price) * 100)
#                                 money_per_bet = stake_per_bet(total_bet=stake, book_maker_odd1=team_1_dictionary_1_money_line_3_way_bet_price,
#                                                               book_maker_odd2=team_2_dictionary_2_handicap_bet_price)
#                                 if money_line_handicap_team_home_goals_number_dictionary_1 * handicap_team_away_goals_number_dictionary_2 > 0:
#                                     print("This is Middle")
#                                 print(f"'{dictionary_3_way_moneyline_1['team_1']}' Vs "
#                                       f"'{dictionary_3_way_handicap_2['team_2']}' "
#                                       f"Winnings:",
#                                       float("{:.2f}".format(arb)), "%")
#                                 print(
#                                     f"bet {float('{:.2f}'.format(money_per_bet[0]))} at {dictionary_3_way_moneyline_1['field']}, "
#                                     f"'{dictionary_3_way_moneyline_1['team_1']}', '{team_1_dictionary_1_money_line_3_way_bet_price}', "
#                                     f"{dictionary_3_way_moneyline_1['field'].split(' ')[2]} "
#                                     f"Link : {dictionary_3_way_moneyline_1['Match_Link']}")
#                                 print(
#                                     f"bet {float('{:.2f}'.format(money_per_bet[1]))} at "
#                                     f"{dictionary_3_way_handicap_2['handicap_3way_label']}, '{dictionary_3_way_handicap_2['team_2']}', "
#                                     f"'{team_2_dictionary_2_handicap_bet_price}', "
#                                     f"{dictionary_3_way_handicap_2['field'].split(' ')[3]} "
#                                     f"Link : {dictionary_3_way_handicap_2['Match_Link']}", '\n')
#                         if money_line_handicap_team_away_goals_number_dictionary_1 + handicap_team_home_goals_number_dictionary_2 >= 0.5:
#                             if ((1/team_2_dictionary_1_money_line_3_way_bet_price) * 100 + (1/team_1_dictionary_2_handicap_bet_price) * 100) < 100:
#                                 arb = 100 - ((1/team_2_dictionary_1_money_line_3_way_bet_price) * 100 + (1/team_1_dictionary_2_handicap_bet_price) * 100)
#                                 money_per_bet = stake_per_bet(total_bet=stake, book_maker_odd1=team_2_dictionary_1_money_line_3_way_bet_price,
#                                                               book_maker_odd2=team_1_dictionary_2_handicap_bet_price)
#                                 if money_line_handicap_team_away_goals_number_dictionary_1 * handicap_team_home_goals_number_dictionary_2 > 0:
#                                     print("This is Middle")
#                                 print(f"'{dictionary_3_way_moneyline_1['team_1']}' Vs "
#                                       f"'{dictionary_3_way_handicap_2['team_2']}' "
#                                       f"Winnings:",
#                                       float("{:.2f}".format(arb)), "%")
#                                 print(
#                                     f"bet {float('{:.2f}'.format(money_per_bet[0]))} at {dictionary_3_way_moneyline_1['field']}, "
#                                     f"'{dictionary_3_way_moneyline_1['team_2']}', '{team_2_dictionary_1_money_line_3_way_bet_price}', "
#                                     f"{dictionary_3_way_moneyline_1['field'].split(' ')[2]} "
#                                     f"Link : {dictionary_3_way_moneyline_1['Match_Link']}")
#                                 print(
#                                     f"bet {float('{:.2f}'.format(money_per_bet[1]))} at "
#                                     f"{dictionary_3_way_handicap_2['handicap_3way_label']}, '{dictionary_3_way_handicap_2['team_1']}', "
#                                     f"'{team_1_dictionary_2_handicap_bet_price}', "
#                                     f"{dictionary_3_way_handicap_2['field'].split(' ')[3]} "
#                                     f"Link : {dictionary_3_way_handicap_2['Match_Link']}", '\n')
#
#                 except KeyError:
#                     pass
#                     # print("Key Error in 'check_for_3_way_moneyline_vs_3_way_handicap_arbs' in 'arb_finder' module")
#
#     except RuntimeError:
#         print('Runtime Error')
#
#     # ΣΒΗΝΕΙΣ ΤΑ DICTIONARIES ΠΟΥ ΕΧΕΙΣ ΕΞΕΤΑΣΕΙ ΜΕΧΡΙ ΤΩΡΑ..
#     for key_for_deleting in key_position_handicap_3_way_dictionary_1_for_delete:
#         # pass
#         # moneyline_3_way_dictionary_1.pop(key_for_deleting, None)
#         del moneyline_3_way_dictionary_1[key_for_deleting]
#         # pprint(moneyline_3_way_dictionary_1[key_for_deleting])
#     for key_for_deleting in key_position_handicap_3_way_dictionary_2_for_delete:
#         # pass
#         # handicap_3_way_dictionary_2.pop(key_for_deleting, None)
#         del handicap_3_way_dictionary_2[key_for_deleting]
#         # pprint(handicap_3_way_dictionary_2[key_for_deleting])
#     # pprint(moneyline_3_way_dictionary_1)
#     # pprint(handicap_3_way_dictionary_2)
#
#
# # Αυστηρά πρώτα το Money_Line και μετά το Double_Chance..
# def check_for_3_way_moneyline_vs_double_chance(moneyline_3_way_dictionary_1, dictionary_double_chance): # ΒΑΛΕ ΔΥΟ ΜΕΤΑΒΛΗΤΕΣ
#     from pprint import pprint
#     from stakes_processor import stake_arbs_final_output
#     key_position_moneyline_3_way_dictionary_1_for_delete = set()
#     key_position_double_chance_dictionary_2_for_delete = set()
#     try:
#         for position_3_way_moneyline_1, dictionary_3_way_moneyline_1 in moneyline_3_way_dictionary_1.items():
#             for position_double_chance_dictionary_2, double_chance_dictionary_2 in dictionary_double_chance.items():
#                 try:
#                     if live_match_check(dictionary_1=dictionary_3_way_moneyline_1, dictionary_2=double_chance_dictionary_2):
#                         key_position_moneyline_3_way_dictionary_1_for_delete.add(position_3_way_moneyline_1)
#                         key_position_double_chance_dictionary_2_for_delete.add(position_double_chance_dictionary_2)
#                         new_dict_money_line_dictionary_1 = {}
#                         new_dict_double_chance_dictionary_2 = {} # double_chance_dictionary_2
#
#                         for label, price in dictionary_3_way_moneyline_1.items():
#                             if "draw_odd" in label:
#                                 new_dict_money_line_dictionary_1[label] = price
#                             elif "team_home_odd" in label:
#                                 new_dict_money_line_dictionary_1[label] = price
#                             elif "team_away_odd" in label:
#                                 new_dict_money_line_dictionary_1[label] = price
#
#                         for label, price in double_chance_dictionary_2.items():
#                             if "Double_Change_1X" in label:
#                                 new_dict_double_chance_dictionary_2[label] = price
#                             elif "Double_Change_12" in label:
#                                 new_dict_double_chance_dictionary_2[label] = price
#                             elif "Double_Change_X2" in label:
#                                 new_dict_double_chance_dictionary_2[label] = price
#
#                         for type_of_money_line_bet, price_of_money_line_bet in new_dict_money_line_dictionary_1.items():
#                             for type_of_double_chance_bet, price_of_double_chance_bet in new_dict_double_chance_dictionary_2.items():
#                                 if type_of_money_line_bet == "draw_odd" and type_of_double_chance_bet == "Double_Change_12":
#                                     price_of_money_line_bet_new_dict = float(price_of_money_line_bet)
#                                     price_of_double_chance_bet_new_dict = float(price_of_double_chance_bet)
#                                     if ((1 / price_of_money_line_bet_new_dict) * 100 + (1 / price_of_double_chance_bet_new_dict) * 100) < 100:
#                                         arb = 100 - ((1 / price_of_money_line_bet_new_dict) * 100 + (1 / price_of_double_chance_bet_new_dict) * 100)
#                                         money_per_bet = stake_arbs_final_output(total_bet=stake, book_maker_odd1=price_of_money_line_bet_new_dict,
#                                                                                 book_maker_odd2=price_of_double_chance_bet_new_dict)
#                                         print(f"'{dictionary_3_way_moneyline_1['team_1']}' Vs "
#                                               f"'{double_chance_dictionary_2['team_2']}' "
#                                               # f":{double_chance_dictionary_2['Date']} "
#                                               f"Winnings:",
#                                               float("{:.2f}".format(arb)), "%")
#                                         print(f"bet {float('{:.2f}'.format(money_per_bet[0]))} at {dictionary_3_way_moneyline_1['field']}: "
#                                               f"'{type_of_money_line_bet}', '{price_of_money_line_bet}', "
#                                               f"{dictionary_3_way_moneyline_1['field'].split(' ')[2]} "
#                                               f"Link : {dictionary_3_way_moneyline_1['Match_Link']}")
#                                         print(f"bet {float('{:.2f}'.format(money_per_bet[1]))} at "
#                                               f"{type_of_double_chance_bet}: '{price_of_double_chance_bet}', "
#                                               f"{double_chance_dictionary_2['field'].split(' ')[2]} "
#                                               f"Link : {double_chance_dictionary_2['Match_Link']}", '\n')
#                                 elif type_of_money_line_bet == "team_home_odd" and type_of_double_chance_bet == "Double_Change_X2":
#                                     price_of_money_line_bet_new_dict = float(price_of_money_line_bet)
#                                     price_of_double_chance_bet_new_dict = float(price_of_double_chance_bet)
#                                     if ((1 / price_of_money_line_bet_new_dict) * 100 + (1 / price_of_double_chance_bet_new_dict) * 100) < 100:
#                                         arb = 100 - ((1 / price_of_money_line_bet_new_dict) * 100 + (1 / price_of_double_chance_bet_new_dict) * 100)
#                                         money_per_bet = stake_arbs_final_output(total_bet=stake, book_maker_odd1=price_of_money_line_bet_new_dict,
#                                                                                 book_maker_odd2=price_of_double_chance_bet_new_dict)
#                                         print(f"'{dictionary_3_way_moneyline_1['team_1']}' Vs "
#                                               f"'{double_chance_dictionary_2['team_2']}' "
#                                               # f"{double_chance_dictionary_2['Date']} "
#                                               f"Winnings:",
#                                               float("{:.2f}".format(arb)), "%")
#                                         print(f"bet {float('{:.2f}'.format(money_per_bet[0]))} at {dictionary_3_way_moneyline_1['field']}: "
#                                               f"'{type_of_money_line_bet}', '{dictionary_3_way_moneyline_1['team_1']}', '{price_of_money_line_bet}', "
#                                               f"{dictionary_3_way_moneyline_1['field'].split(' ')[2]} "
#                                               f"Link : {dictionary_3_way_moneyline_1['Match_Link']}")
#                                         print(f"bet {float('{:.2f}'.format(money_per_bet[1]))} at "
#                                               f"{type_of_double_chance_bet}: '{price_of_double_chance_bet}', "
#                                               f"{double_chance_dictionary_2['field'].split(' ')[2]} "
#                                               f"Link : {double_chance_dictionary_2['Match_Link']}", '\n')
#                                 elif type_of_money_line_bet == "team_away_odd" and type_of_double_chance_bet == "Double_Change_1X":
#                                     price_of_money_line_bet_new_dict = float(price_of_money_line_bet)
#                                     price_of_double_chance_bet_new_dict = float(price_of_double_chance_bet)
#                                     if ((1 / price_of_money_line_bet_new_dict) * 100 + (1 / price_of_double_chance_bet_new_dict) * 100) < 100:
#                                         arb = 100 - ((1 / price_of_money_line_bet_new_dict) * 100 + (1 / price_of_double_chance_bet_new_dict) * 100)
#                                         money_per_bet = stake_arbs_final_output(total_bet=stake, book_maker_odd1=price_of_money_line_bet_new_dict,
#                                                                                 book_maker_odd2=price_of_double_chance_bet_new_dict)
#                                         print(f"'{dictionary_3_way_moneyline_1['team_1']}' Vs "
#                                               f"'{double_chance_dictionary_2['team_2']}' "
#                                               # f"{double_chance_dictionary_2['Date']} "
#                                               f"Winnings:",
#                                               float("{:.2f}".format(arb)), "%")
#                                         print(f"bet {float('{:.2f}'.format(money_per_bet[0]))} at {dictionary_3_way_moneyline_1['field']}: "
#                                               f"'{type_of_money_line_bet}', '{dictionary_3_way_moneyline_1['team_2']}', '{price_of_money_line_bet}', "
#                                               f"{dictionary_3_way_moneyline_1['field'].split(' ')[2]} "
#                                               f"Link : {dictionary_3_way_moneyline_1['Match_Link']}")
#                                         print(f"bet {float('{:.2f}'.format(money_per_bet[1]))} at "
#                                               f"{type_of_double_chance_bet}: '{price_of_double_chance_bet}', "
#                                               f"{double_chance_dictionary_2['field'].split(' ')[2]} "
#                                               f"Link : {double_chance_dictionary_2['Match_Link']}", '\n')
#                 except KeyError:
#                     pass
#                     # print("Key Error With: 'check_for_3_way_moneyline_vs_double_chance' in arb_finder module ", '\n')
#
#     except RuntimeError:
#         print("Runtime Error")
#
#     # ΣΒΗΝΕΙΣ ΤΑ DICTIONARIES ΠΟΥ ΕΧΕΙΣ ΕΞΕΤΑΣΕΙ ΜΕΧΡΙ ΤΩΡΑ..
#     for key_for_deleting in key_position_moneyline_3_way_dictionary_1_for_delete:
#         # pass
#         # moneyline_3_way_dictionary_1.pop(key_for_deleting, None)
#         del moneyline_3_way_dictionary_1[key_for_deleting]
#         # pprint(moneyline_3_way_dictionary_1[key_for_deleting])
#     for key_for_deleting in key_position_double_chance_dictionary_2_for_delete:
#         # pass
#         # dictionary_double_chance.pop(key_for_deleting, None)
#         del dictionary_double_chance[key_for_deleting]
#         # pprint(dictionary_double_chance[key_for_deleting])
#     # pprint(moneyline_3_way_dictionary_1)
#     # pprint(dictionary_double_chance)
#
#
# # Μόνο Both_Teams_To_Score Here.
# def check_for_both_teams_to_score(both_teams_to_score_dictionary_1, both_teams_to_score_dictionary_2): # ΒΑΛΕ ΔΥΟ ΜΕΤΑΒΛΗΤΕΣ
#     from pprint import pprint
#     from stakes_processor import stake_arbs_final_output
#     key_position_both_teams_to_score_dictionary_1_for_delete = set()
#     key_position_both_teams_to_score_dictionary_2_for_delete = set()
#     try:
#         for position_both_teams_dictionary_1, both_teams_score_dictionary_1 in both_teams_to_score_dictionary_1.items():
#             for position_both_teams_dictionary_2, both_teams_score_dictionary_2 in both_teams_to_score_dictionary_2.items():
#                 try:
#                     if live_match_check(dictionary_1=both_teams_score_dictionary_1, dictionary_2=both_teams_score_dictionary_2):
#                         key_position_both_teams_to_score_dictionary_1_for_delete.add(position_both_teams_dictionary_1)
#                         key_position_both_teams_to_score_dictionary_2_for_delete.add(position_both_teams_dictionary_2)
#                         # new_dict_money_line_dictionary_1 = {}
#                         # new_dict_double_chance_dictionary_2 = {} # both_teams_score_dictionary_2
#                         price_of_yes_dictionary_1 = float(both_teams_score_dictionary_1['both_teams_to_score_yes'].split(':')[1])
#                         price_of_no_dictionary_1 = float(both_teams_score_dictionary_1['both_teams_to_score_no'].split(':')[1])
#                         price_of_yes_dictionary_2 = float(both_teams_score_dictionary_2['both_teams_to_score_yes'].split(':')[1])
#                         price_of_no_dictionary_2 = float(both_teams_score_dictionary_2['both_teams_to_score_no'].split(':')[1])
#                         if ((1 / price_of_yes_dictionary_1) * 100 + (1 / price_of_no_dictionary_2) * 100) < 100:
#                             arb = 100 - ((1 / price_of_yes_dictionary_1) * 100 + (1 / price_of_no_dictionary_2) * 100)
#                             money_per_bet = stake_arbs_final_output(total_bet=stake, book_maker_odd1=price_of_yes_dictionary_1,
#                                                                     book_maker_odd2=price_of_no_dictionary_2)
#                             print(f"'{both_teams_score_dictionary_1['team_1']}' Vs '{both_teams_score_dictionary_2['team_2']}' "
#                                   # f"Its a Live :{both_teams_score_dictionary_1['Date']} "
#                                   f"Winnings:", float("{:.2f}".format(arb)), "%")
#                             print(f"bet {float('{:.2f}'.format(money_per_bet[0]))} at {both_teams_score_dictionary_1['field']}: "
#                                   f"'{both_teams_score_dictionary_1['both_teams_to_score_yes']}', "
#                                   f"{both_teams_score_dictionary_1['field'].split(' ')[4]} Link : "
#                                   f"{both_teams_score_dictionary_1['Match_Link']}")
#                             print(f"bet {float('{:.2f}'.format(money_per_bet[1]))} at {both_teams_score_dictionary_2['field']}: "
#                                   f"'{both_teams_score_dictionary_2['both_teams_to_score_no']}', {both_teams_score_dictionary_2['field'].split(' ')[4]} "
#                                   f"Link : {both_teams_score_dictionary_2['Match_Link']}", '\n')
#                         if ((1 / price_of_no_dictionary_1) * 100 + (1 / price_of_yes_dictionary_2) * 100) < 100:
#                             arb = 100 - ((1 / price_of_no_dictionary_1) * 100 + (1 / price_of_yes_dictionary_2) * 100)
#                             money_per_bet = stake_arbs_final_output(total_bet=stake, book_maker_odd1=price_of_no_dictionary_1,
#                                                                     book_maker_odd2=price_of_yes_dictionary_2)
#                             print(f"'{both_teams_score_dictionary_1['team_1']}' Vs '{both_teams_score_dictionary_2['team_2']}' "
#                                   # f":{both_teams_score_dictionary_1['Date']} "
#                                   f"Winnings:", float("{:.2f}".format(arb)), "%")
#                             print(f"bet {float('{:.2f}'.format(money_per_bet[0]))} at {both_teams_score_dictionary_1['field']}: "
#                                   f"'{both_teams_score_dictionary_1['both_teams_to_score_no']}', {both_teams_score_dictionary_1['field'].split(' ')[4]} "
#                                   f"Link : {both_teams_score_dictionary_1['Match_Link']}".replace("(", "").replace(")", ""))
#                             print(f"bet {float('{:.2f}'.format(money_per_bet[1]))} at {both_teams_score_dictionary_2['field']}: "
#                                   f"'{both_teams_score_dictionary_2['both_teams_to_score_yes']}', {both_teams_score_dictionary_2['field'].split(' ')[4]} "
#                                   f"Link : {both_teams_score_dictionary_2['Match_Link']}", '\n')
#                 except KeyError:
#                     pass
#                     # print("Key Error in 'check_for_both_teams_to_score' in 'arb_finder' module")
#
#     except RuntimeError:
#         print("Runtime Error")
#
#     # ΣΒΗΝΕΙΣ ΤΑ DICTIONARIES ΠΟΥ ΕΧΕΙΣ ΕΞΕΤΑΣΕΙ ΜΕΧΡΙ ΤωΡΑ..
#     for key_for_deleting in key_position_both_teams_to_score_dictionary_1_for_delete:
#         # pass
#         # both_teams_to_score_dictionary_1.pop(key_for_deleting, None)
#         del both_teams_to_score_dictionary_1[key_for_deleting]
#         # pprint(both_teams_to_score_dictionary_1[key_for_deleting])
#     for key_for_deleting in key_position_both_teams_to_score_dictionary_2_for_delete:
#         # pass
#         # both_teams_to_score_dictionary_2.pop(key_for_deleting, None)
#         del both_teams_to_score_dictionary_2[key_for_deleting]
#         # pprint(both_teams_to_score_dictionary_2[key_for_deleting])
#     # pprint(both_teams_to_score_dictionary_1)
#     # pprint(both_teams_to_score_dictionary_2)
#     # print("THE END")
#
#     # Ξανα Κοίτα τα Dates.. Στα ΜΗ live matches οποσδήποτε να ταιριάζουν και τα Dates..
#     # Συνέχισε με τα Middlewares.. και VPN.(Για να δουλέψει το VPN βάλε Gecko Driver.) DONE !
#
#     # Το Spider στην Pinnacle Δουλεύει μέχρι την επόμενη αναβάθμηση. Για να δούμε !
#
#     # PACKAGE Αυριο !