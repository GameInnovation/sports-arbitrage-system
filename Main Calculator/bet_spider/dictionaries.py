# All Bookmakers Dictionaries Comes Here.
# Εδώ φιλτράρουμε τα δεδομένα διότι μερικά είναι αλλοιωμένα.
# from time import sleep
# from pprint import pprint

non_cleaned_dictionaries = {'dictionary_bet_over_opap': {},
                            'dictionary_bet_under_opap': {},
                            'dictionary_bet_over_pinnacle': {},
                            'dictionary_bet_under_pinnacle': {},
                            'dictionary_team_home_over_opap': {},
                            'dictionary_team_home_under_opap': {},
                            'dictionary_team_home_over_pinnacle': {},
                            'dictionary_team_home_under_pinnacle': {},
                            'dictionary_team_away_over_opap': {},
                            'dictionary_team_away_under_opap': {},
                            'dictionary_team_away_over_pinnacle': {},
                            'dictionary_team_away_under_pinnacle': {},
                            'dictionary_2_way_handicap_home_team_opap': {},
                            'dictionary_2_way_handicap_away_team_opap': {},
                            'dictionary_2_way_handicap_home_team_pinnacle': {},
                            'dictionary_2_way_handicap_away_team_pinnacle': {},
                            'dictionary_3_way_handicap_opap': {},
                            'dictionary_3_way_handicap_pinnacle': {},
                            'dictionary_double_chance_opap': {},
                            'dictionary_double_chance_pinnacle': {},
                            'dictionary_both_teams_to_score_opap': {},
                            'dictionary_both_teams_to_score_pinnacle': {},
                            'dictionary_money_line_opap': {},
                            'dictionary_money_line_pinnacle': {},
                            # Απο αυτό έχεις μόνο του OPAP. Δεν χρειάζεται της Pinnacle.
                            'dictionary_rest_of_the_match_opap': {}}

dictionaries_with_bet_data = {'dictionary_bet_over_opap': {},
                              'dictionary_bet_under_opap': {},
                              'dictionary_bet_over_pinnacle': {},
                              'dictionary_bet_under_pinnacle': {},
                              'dictionary_team_home_over_opap': {},
                              'dictionary_team_home_under_opap': {},
                              'dictionary_team_home_over_pinnacle': {},
                              'dictionary_team_home_under_pinnacle': {},
                              'dictionary_team_away_over_opap': {},
                              'dictionary_team_away_under_opap': {},
                              'dictionary_team_away_over_pinnacle': {},
                              'dictionary_team_away_under_pinnacle': {},
                              'dictionary_2_way_handicap_home_team_opap': {},
                              'dictionary_2_way_handicap_away_team_opap': {},
                              'dictionary_2_way_handicap_home_team_pinnacle': {},
                              'dictionary_2_way_handicap_away_team_pinnacle': {},
                              'dictionary_3_way_handicap_opap': {},
                              'dictionary_3_way_handicap_pinnacle': {},
                              'dictionary_double_chance_opap': {},
                              'dictionary_double_chance_pinnacle': {},
                              'dictionary_both_teams_to_score_opap': {},
                              'dictionary_both_teams_to_score_pinnacle': {},
                              'dictionary_money_line_opap': {},
                              'dictionary_money_line_pinnacle': {},
                              # Απο αυτό έχεις μόνο του OPAP. Δεν χρειάζεται της Pinnacle.
                              'dictionary_rest_of_the_match_opap': {}}


# import json
# from pprint import pprint
# from pathlib import Path
# def load_json():  # Load And Delete every data after load..

#         json_files = Path(folder).glob("*.json")
#         for json_file in json_files:
#             # print(json_file)
#             for dictionary in non_cleaned_dictionaries:
#                 # print(dictionary)
#                 # print(str(json_file).split('\\')[3].split(".")[0]) # == str(dictionary))
#                 if str(json_file).split('\\')[4].split(".")[0] == str(dictionary):
#                     # print(f'No records for "{dictionary}" yet')
#                     try:
#                         with open(json_file) as f:
#                             non_cleaned_dictionaries[dictionary].update(json.load(f))
#                     except json.decoder.JSONDecodeError:
#                         # pass
#                         print(f'No records for {str([dictionary])} yet')
#                     # with open(json_file, 'w') as f:
#                     #     f.write(json.dumps({}))


def create_new_cleaned_dictionary(position, dictionary):
    void_dictionary= {}
    void_dictionary[position] = dictionary
    return void_dictionary


def data_cleaner():
    # load_json()

    for dictionary_category, no_clean_dictionaries in non_cleaned_dictionaries.items():
        for cleaned_dictionary_category, cleaned_dictionaries in dictionaries_with_bet_data.items():
            if dictionary_category == cleaned_dictionary_category:
                for position, dictionary in no_clean_dictionaries.items():
                    # pprint(no_clean_dictionaries)
                    try:
                        # pprint(dictionary)
                        if dictionary["team_1"] and dictionary["team_2"] and dictionary["field"] and dictionary["Match_Link"]\
                                and dictionary["league_name"]:
                            # pprint(dictionaries_with_bet_data[cleaned_dictionary_category])
                            # New Code
                            if position in dictionaries_with_bet_data[cleaned_dictionary_category]:
                                new_non_clean_incoming_dictionary = create_new_cleaned_dictionary(position=position, dictionary=dictionary)
                                dictionaries_with_bet_data[cleaned_dictionary_category][position] = new_non_clean_incoming_dictionary[position]
                                # dictionaries_with_bet_data[cleaned_dictionary_category][position].update(new_non_clean_incoming_dictionary[position])
                                # pprint(dictionaries_with_bet_data)
                            elif position not in dictionaries_with_bet_data[cleaned_dictionary_category]:
                                new_non_clean_incoming_dictionary = create_new_cleaned_dictionary(position=position, dictionary=dictionary)
                                # pprint(new_non_clean_incoming_dictionary[position])
                                dictionaries_with_bet_data[cleaned_dictionary_category].update(new_non_clean_incoming_dictionary)
                                # pprint(dictionaries_with_bet_data)

                            # End New Code.
                            # dictionaries_with_bet_data[cleaned_dictionary_category].update(create_new_cleaned_dictionary(position=position,
                            #                                                                                              dictionary=dictionary))

                            # pprint(non_cleaned_dictionaries)
                            # pprint(dictionaries_with_bet_data)
                            # dictionaries_with_bet_data[cleaned_dictionary_category] = create_new_cleaned_dictionary(position=position,
                            #                                                                                         dictionary=dictionary)
                    except KeyError:
                        pass

    for dictionary_category, dictionaries in non_cleaned_dictionaries.items():
        dictionaries.clear()