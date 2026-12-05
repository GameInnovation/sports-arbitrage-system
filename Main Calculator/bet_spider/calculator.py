from arb_finder import check_for_over_under_arbs, check_for_team_over_under_arbs,\
    check_for_3_way_handicap_vs_2_way_handicap_arbs, \
    check_for_3_way_moneyline_vs_2_way_3_way_handicap_arbs, \
    check_for_3_way_moneyline_vs_3_way_handicap_double_chance_arbs, check_for_both_teams_to_score
# from threading import *
# # import runner
# # import scrapy
# import time
from pprint import pprint
import json
from dictionaries import dictionaries_with_bet_data, data_cleaner
from json_loader import load_json

# ΕΔΩ ΔΗΜΙΟΥΡΓΕΙΣ ΤΑ DICTIONARY ΤΩΝ ΚΑΡΤΕΛΩΝ, ΟΠΩΣ ΕΡΧΟΝΤΑΙ ΑΠΟ ΤΑ SPIDERS. ΚΑΙ ΜΕΤΑ ΤΑ ΣΤΕΛΝΕΙΣ ΣΤΟΝ ARB-FINDER

element_position_opap = 0
element_position_pinnacle = 0

# These Are Not Lists. They are Dictionaries.
# dictionary_bet_over_opap = {}
# dictionary_bet_over_pinnacle = {}
# dictionary_bet_under_opap = {}
# dictionary_bet_under_pinnacle = {}
#
# dictionary_team_home_over_opap = {}
# dictionary_team_home_under_opap = {}
# dictionary_team_home_over_pinnacle = {}
# dictionary_team_home_under_pinnacle = {}
#
# dictionary_team_away_over_opap = {}
# dictionary_team_away_under_opap = {}
# dictionary_team_away_over_pinnacle = {}
# dictionary_team_away_under_pinnacle = {}
#
# dictionary_3_way_handicap_opap = {}
# dictionary_double_chance_opap = {}
# dictionary_money_line_opap = {}
#
# dictionary_3_way_handicap_pinnacle = {}
# dictionary_double_chance_pinnacle = {}
# dictionary_money_line_pinnacle = {}
#
# dictionary_2_way_handicap_home_team_pinnacle = {}
# dictionary_2_way_handicap_away_team_pinnacle = {}
# dictionary_2_way_handicap_home_team_opap = {}
# dictionary_2_way_handicap_away_team_opap = {}
#
# dictionary_both_teams_to_score_opap = {}
# dictionary_both_teams_to_score_pinnacle = {}
#
#
# # ΤΑ TOTAL BET OVER UNDER
# def bet_over_arb_finder_opap(position, bet_over_opap_list):
#     dictionary_bet_over_opap[position] = bet_over_opap_list
#     return
#
#
# def bet_over_arb_finder_pinnacle(position, bet_over_pinnacle_list):
#     dictionary_bet_over_pinnacle[position] = bet_over_pinnacle_list
#     return
#
#
# def bet_under_arb_finder_opap(position, bet_under_opap_list):
#     dictionary_bet_under_opap[position] = bet_under_opap_list
#     return
#
#
# def bet_under_arb_finder_pinnacle(position, bet_under_pinnacle_list):
#     dictionary_bet_under_pinnacle[position] = bet_under_pinnacle_list
#     return
#
#
# def team_home_bet_over_arb_finder_opap(position, team_home_over_opap_dictionary):
#     dictionary_team_home_over_opap[position] = team_home_over_opap_dictionary
#     return
#
#
# def team_home_bet_under_arb_finder_opap(position, team_home_under_opap_dictionary):
#     dictionary_team_home_under_opap[position] = team_home_under_opap_dictionary
#     return
#
#
# def team_away_bet_over_arb_finder_opap(position, team_away_over_opap_dictionary):
#     dictionary_team_away_over_opap[position] = team_away_over_opap_dictionary
#     return
#
#
# def team_away_bet_under_arb_finder_opap(position, team_away_under_opap_dictionary):
#     dictionary_team_away_under_opap[position] = team_away_under_opap_dictionary
#     return
#
#
# def team_home_bet_over_arb_finder_pinnacle(position, team_home_over_pinnacle_dictionary):
#     dictionary_team_home_over_pinnacle[position] = team_home_over_pinnacle_dictionary
#     return
#
#
# def team_home_bet_under_arb_finder_pinnacle(position, team_home_under_pinnacle_dictionary):
#     dictionary_team_home_under_pinnacle[position] = team_home_under_pinnacle_dictionary
#     return
#
#
# def team_away_bet_over_arb_finder_pinnacle(position, team_away_over_pinnacle_dictionary):
#     dictionary_team_away_over_pinnacle[position] = team_away_over_pinnacle_dictionary
#     return
#
#
# def team_away_bet_under_arb_finder_pinnacle(position, team_away_under_pinnacle_dictionary):
#     dictionary_team_away_under_pinnacle[position] = team_away_under_pinnacle_dictionary
#     return
#
#
# def handicap_3_way_dictionary_pinnacle(position, dictionary_3_way_pinnacle):
#     dictionary_3_way_handicap_pinnacle[position] = dictionary_3_way_pinnacle
#     return
#
#
# def handicap_3_way_dictionary_opap(position, dictionary_3_way_opap):
#     dictionary_3_way_handicap_opap[position] = dictionary_3_way_opap
#     return
#
#
# def handicap_2_way_dictionary_pinnacle(position, dictionary_2_way_pinnacle):
#     if "handicap_2way_team_1_price" in dictionary_2_way_pinnacle:
#         dictionary_2_way_handicap_home_team_pinnacle[position] = dictionary_2_way_pinnacle
#         return
#     elif "handicap_2way_team_2_price" in dictionary_2_way_pinnacle:
#         dictionary_2_way_handicap_away_team_pinnacle[position] = dictionary_2_way_pinnacle
#         return
#
#
# def handicap_2_way_dictionary_opap(position, dictionary_2_way_opap):
#     if "handicap_2way_team_1_price" in dictionary_2_way_opap:
#         dictionary_2_way_handicap_home_team_opap[position] = dictionary_2_way_opap
#         return
#     elif "handicap_2way_team_2_price" in dictionary_2_way_opap:
#         dictionary_2_way_handicap_away_team_opap[position] = dictionary_2_way_opap
#         return
#
#
# def moneyline_3_way_dictionary_pinnacle(position, dictionary_money_line_3_way_pinnacle):
#     dictionary_money_line_pinnacle[position] = dictionary_money_line_3_way_pinnacle
#     return
#
#
# def moneyline_3_way_dictionary_opap(position, dictionary_money_line_3_way_opap):
#     dictionary_money_line_opap[position] = dictionary_money_line_3_way_opap
#     return
#
#
# def both_teams_to_score_opap(position, dictionary_both_teams_to_score_by_opap):
#     dictionary_both_teams_to_score_opap[position] = dictionary_both_teams_to_score_by_opap
#     return
#
#
# def both_teams_to_score_pinnacle(position, dictionary_both_teams_to_score_by_pinnacle):
#     dictionary_both_teams_to_score_pinnacle[position] = dictionary_both_teams_to_score_by_pinnacle
#     return
#
#
# def double_chance_opap(position, dictionary_double_chance):
#     dictionary_double_chance_opap[position] = dictionary_double_chance
#     return
#
#
# def double_chance_pinnacle(position, dictionary_double_chance):
#     dictionary_double_chance_pinnacle[position] = dictionary_double_chance
#     return


# This is The Calculator.
def go_for_arbs_if_pass_check():

    load_json()
    data_cleaner()

    check_for_over_under_arbs(over=dictionaries_with_bet_data['dictionary_bet_over_opap'],
                              under=dictionaries_with_bet_data['dictionary_bet_under_pinnacle'])
    check_for_over_under_arbs(over=dictionaries_with_bet_data['dictionary_bet_over_pinnacle'],
                              under=dictionaries_with_bet_data['dictionary_bet_under_opap'])

    check_for_team_over_under_arbs(over=dictionaries_with_bet_data['dictionary_team_home_over_opap'],
                                   under=dictionaries_with_bet_data['dictionary_team_home_under_pinnacle'])
    check_for_team_over_under_arbs(over=dictionaries_with_bet_data['dictionary_team_home_over_pinnacle'],
                                   under=dictionaries_with_bet_data['dictionary_team_home_under_opap'])
    check_for_team_over_under_arbs(over=dictionaries_with_bet_data['dictionary_team_away_over_opap'],
                                   under=dictionaries_with_bet_data['dictionary_team_away_under_pinnacle'])
    check_for_team_over_under_arbs(over=dictionaries_with_bet_data['dictionary_team_away_over_pinnacle'],
                                   under=dictionaries_with_bet_data['dictionary_team_away_under_opap'])

    check_for_3_way_moneyline_vs_2_way_3_way_handicap_arbs(moneyline_3_way_dictionary_1=dictionaries_with_bet_data['dictionary_money_line_pinnacle'],
                                                           handicap_2_way_dictionary_2_home=dictionaries_with_bet_data[
                                                               'dictionary_2_way_handicap_home_team_opap'],
                                                           handicap_2_way_dictionary_2_away=dictionaries_with_bet_data[
                                                               'dictionary_2_way_handicap_away_team_opap'],
                                                           dictionary_3_way_handicap=dictionaries_with_bet_data['dictionary_3_way_handicap_opap'],
                                                           dictionary_double_chance=dictionaries_with_bet_data['dictionary_double_chance_opap'])

    check_for_3_way_moneyline_vs_2_way_3_way_handicap_arbs(moneyline_3_way_dictionary_1=dictionaries_with_bet_data['dictionary_rest_of_the_match_opap'],
                                                           handicap_2_way_dictionary_2_home=dictionaries_with_bet_data[
                                                               'dictionary_2_way_handicap_home_team_pinnacle'],
                                                           handicap_2_way_dictionary_2_away=dictionaries_with_bet_data[
                                                               'dictionary_2_way_handicap_away_team_pinnacle'], dictionary_3_way_handicap={},
                                                           dictionary_double_chance={})

    check_for_3_way_moneyline_vs_3_way_handicap_double_chance_arbs(moneyline_3_way_dictionary_1=dictionaries_with_bet_data['dictionary_money_line_opap'],
                                                                   handicap_3_way_dictionary_2=dictionaries_with_bet_data[
                                                                       'dictionary_3_way_handicap_pinnacle'],
                                                                   dictionary_double_chance=dictionaries_with_bet_data[
                                                                       'dictionary_double_chance_pinnacle'])

    # Both Teams To Score δεν έχει σημσσία η προτερεότητα. ΜΟΝΟ BOTH_TEAMS_TO_SCORE.

    check_for_both_teams_to_score(both_teams_to_score_dictionary_1=dictionaries_with_bet_data['dictionary_both_teams_to_score_opap'],
                                  both_teams_to_score_dictionary_2=dictionaries_with_bet_data['dictionary_both_teams_to_score_pinnacle'])

    check_for_3_way_handicap_vs_2_way_handicap_arbs(handicap_3_way_dictionary_1=dictionaries_with_bet_data['dictionary_3_way_handicap_pinnacle'],
                                                    handicap_2_way_dictionary_2_home=dictionaries_with_bet_data[
                                                        'dictionary_2_way_handicap_home_team_opap'],
                                                    handicap_2_way_dictionary_2_away=dictionaries_with_bet_data[
                                                        'dictionary_2_way_handicap_away_team_opap'])

    # -20 Euro έδωσε αυτό. Κοίτα το πάλι.
    # check_for_3_way_handicap_arbs(handicap_3_way_dictionary_1=dictionaries_with_bet_data['dictionary_3_way_handicap_opap'],
    #                               handicap_3_way_dictionary_2=dictionaries_with_bet_data['dictionary_3_way_handicap_pinnacle'])

    # Αυστηρά πρώτα το 3_way_handicap_dictionary(opap) και μετά το 2_way_handicap_dictionary away and home Pinnacle.
    # Μόνο handicap_3_way Pinnacle και Μόνο Handica_2_way Οπαπ.

    # Φτιαγμένο τριπλό.

    # check_for_3_way_handicap_vs_2_way_handicap_arbs(handicap_3_way_dictionary_1=dictionaries_with_bet_data[
    #     'dictionary_3_way_handicap_pinnacle'], handicap_2_way_dictionary_2=dictionaries_with_bet_data['dictionary_2_way_handicap_away_team_opap'])

    # Αυστηρά πρώτα το Money_line.. Αντι για Money Line OPAP βάζω rest of the Match OPAP.

    # check_for_3_way_moneyline_vs_2_way_3_way_handicap_arbs(moneyline_3_way_dictionary_1=dictionaries_with_bet_data['dictionary_rest_of_the_match_opap'],
    #                                                        handicap_2_way_dictionary_2_away=dictionaries_with_bet_data['dictionary_2_way_handicap_away_team_pinnacle'])

    # Money Line Pinnacle και Hansicap 2_Way Opap. Φτιαγμένο 5πλό.

    # check_for_3_way_moneyline_vs_2_way_handicap_arbs(moneyline_3_way_dictionary_1=dictionaries_with_bet_data['dictionary_money_line_pinnacle'],
    #                                                  handicap_2_way_dictionary_2_away_opap=dictionaries_with_bet_data['dictionary_2_way_handicap_away_team_opap'])
    # Αυστηρά πρώτα τα Money_Line..
    # check_for_3_way_moneyline_vs_3_way_handicap_arbs(moneyline_3_way_dictionary_1=dictionaries_with_bet_data['dictionary_money_line_pinnacle'],
    #                                                  handicap_3_way_dictionary_2=dictionaries_with_bet_data['dictionary_3_way_handicap_opap'])

    # # Αυστηρά πρώτα τα Money_Line..
    # check_for_3_way_moneyline_vs_double_chance(moneyline_3_way_dictionary_1=sn7,
    #                                            dictionary_double_chance=sn8)

    # check_for_3_way_moneyline_vs_double_chance(moneyline_3_way_dictionary_1=dictionaries_with_bet_data['dictionary_money_line_opap'],
    #                                            dictionary_double_chance=dictionaries_with_bet_data['dictionary_double_chance_pinnacle'])

    # check_for_3_way_moneyline_vs_double_chance(moneyline_3_way_dictionary_1=dictionaries_with_bet_data['dictionary_money_line_pinnacle'],
    #                                            dictionary_double_chance=dictionaries_with_bet_data['dictionary_double_chance_opap'])

    # Βάλε και Corners.
    # Κάνε σχεδιάγραμμα χάρτη.








