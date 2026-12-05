# Define here the models for your scraped items
#
# See documentation in:


import scrapy
from scrapy.loader.processors import TakeFirst, MapCompose


def convert_to_numerus_3_way_handicap(handicap_3way_label):
    handicap_3way_label_list = list(handicap_3way_label)

    first_team_index_handicap = handicap_3way_label_list.index(" ")
    if (handicap_3way_label_list[first_team_index_handicap + 1]) not in "+ -":
        handicap_3way_label_list.insert(first_team_index_handicap + 1, "+")

    second_team_index_handicap = handicap_3way_label_list.index(":")
    if (handicap_3way_label_list[second_team_index_handicap + 1]) not in "+ -":
        handicap_3way_label_list.insert(second_team_index_handicap + 1, "+")

    return "".join(handicap_3way_label_list)


def convert_to_live_minute(live_period_minute):
    half = 0
    if not live_period_minute:
        return "No Time Data"
    if len(live_period_minute) == 0:
        return "No Live_Minute Data"
    if live_period_minute == "HT":
        return "No Data About Time"
    live_minute = int(live_period_minute[-3:-1])
    live_half = live_period_minute[0:2]
    if live_half == "HT":
        half = 45
    elif live_half == "1H":
        half = 0
    elif live_half == "2H":
        half = 45
    else:
        return "No Live Time Data"

    live_minute_converted = half + live_minute
    return f'{live_minute_converted}'


# ΜΟΝΟ ΓΙΑ PINNACLE ΕΧΕΙ DATE..
class NoLiveDataPinnacle(scrapy.Item):
    Date = scrapy.Field(output_processor=TakeFirst())
    live_minute = scrapy.Field(
        input_processor=MapCompose(convert_to_live_minute),
        output_processor=TakeFirst())
    team_1 = scrapy.Field(output_processor=TakeFirst())
    team_2 = scrapy.Field(output_processor=TakeFirst())
    league_name = scrapy.Field(output_processor=TakeFirst())
    Match_Link = scrapy.Field(output_processor=TakeFirst())
    team_1_home_score = scrapy.Field(output_processor=TakeFirst())
    team_2_away_score = scrapy.Field(output_processor=TakeFirst())


class TotalTeamHomeOverPinnacle(scrapy.Item):
    live_minute = scrapy.Field(
        input_processor=MapCompose(convert_to_live_minute),
        output_processor=TakeFirst())
    team_1_home_score = scrapy.Field(output_processor=TakeFirst())
    team_2_away_score = scrapy.Field(output_processor=TakeFirst())
    field = scrapy.Field(output_processor=TakeFirst())
    Date = scrapy.Field(output_processor=TakeFirst())
    team_1 = scrapy.Field(output_processor=TakeFirst())
    team_2 = scrapy.Field(output_processor=TakeFirst())
    Match_Link = scrapy.Field(output_processor=TakeFirst())
    team_home = scrapy.Field(output_processor=TakeFirst())
    league_name = scrapy.Field(output_processor=TakeFirst())
    team_home_over_25 = scrapy.Field(output_processor=TakeFirst())
    team_home_over_50 = scrapy.Field(output_processor=TakeFirst())
    team_home_over_75 = scrapy.Field(output_processor=TakeFirst())
    team_home_over_100 = scrapy.Field(output_processor=TakeFirst())
    team_home_over_125 = scrapy.Field(output_processor=TakeFirst())
    team_home_over_150 = scrapy.Field(output_processor=TakeFirst())
    team_home_over_175 = scrapy.Field(output_processor=TakeFirst())
    team_home_over_200 = scrapy.Field(output_processor=TakeFirst())
    team_home_over_225 = scrapy.Field(output_processor=TakeFirst())
    team_home_over_250 = scrapy.Field(output_processor=TakeFirst())
    team_home_over_275 = scrapy.Field(output_processor=TakeFirst())
    team_home_over_300 = scrapy.Field(output_processor=TakeFirst())
    team_home_over_325 = scrapy.Field(output_processor=TakeFirst())
    team_home_over_350 = scrapy.Field(output_processor=TakeFirst())
    team_home_over_375 = scrapy.Field(output_processor=TakeFirst())
    team_home_over_400 = scrapy.Field(output_processor=TakeFirst())
    team_home_over_425 = scrapy.Field(output_processor=TakeFirst())
    team_home_over_450 = scrapy.Field(output_processor=TakeFirst())
    team_home_over_475 = scrapy.Field(output_processor=TakeFirst())
    team_home_over_500 = scrapy.Field(output_processor=TakeFirst())
    team_home_over_550 = scrapy.Field(output_processor=TakeFirst())
    team_home_over_650 = scrapy.Field(output_processor=TakeFirst())


class TotalTeamHomeUnderPinnacle(scrapy.Item):
    live_minute = scrapy.Field(
        input_processor=MapCompose(convert_to_live_minute),
        output_processor=TakeFirst())
    team_1_home_score = scrapy.Field(output_processor=TakeFirst())
    team_2_away_score = scrapy.Field(output_processor=TakeFirst())
    field = scrapy.Field(output_processor=TakeFirst())
    Date = scrapy.Field(output_processor=TakeFirst())
    team_1 = scrapy.Field(output_processor=TakeFirst())
    team_2 = scrapy.Field(output_processor=TakeFirst())
    Time = scrapy.Field(output_processor=TakeFirst())
    Match_Link = scrapy.Field(output_processor=TakeFirst())
    team_home = scrapy.Field(output_processor=TakeFirst())
    league_name = scrapy.Field(output_processor=TakeFirst())
    team_home_under_25 = scrapy.Field(output_processor=TakeFirst())
    team_home_under_50 = scrapy.Field(output_processor=TakeFirst())
    team_home_under_75 = scrapy.Field(output_processor=TakeFirst())
    team_home_under_100 = scrapy.Field(output_processor=TakeFirst())
    team_home_under_125 = scrapy.Field(output_processor=TakeFirst())
    team_home_under_150 = scrapy.Field(output_processor=TakeFirst())
    team_home_under_175 = scrapy.Field(output_processor=TakeFirst())
    team_home_under_200 = scrapy.Field(output_processor=TakeFirst())
    team_home_under_225 = scrapy.Field(output_processor=TakeFirst())
    team_home_under_250 = scrapy.Field(output_processor=TakeFirst())
    team_home_under_275 = scrapy.Field(output_processor=TakeFirst())
    team_home_under_300 = scrapy.Field(output_processor=TakeFirst())
    team_home_under_325 = scrapy.Field(output_processor=TakeFirst())
    team_home_under_350 = scrapy.Field(output_processor=TakeFirst())
    team_home_under_375 = scrapy.Field(output_processor=TakeFirst())
    team_home_under_400 = scrapy.Field(output_processor=TakeFirst())
    team_home_under_425 = scrapy.Field(output_processor=TakeFirst())
    team_home_under_450 = scrapy.Field(output_processor=TakeFirst())
    team_home_under_475 = scrapy.Field(output_processor=TakeFirst())
    team_home_under_500 = scrapy.Field(output_processor=TakeFirst())
    team_home_under_550 = scrapy.Field(output_processor=TakeFirst())
    team_home_under_650 = scrapy.Field(output_processor=TakeFirst())


class TotalTeamAwayUnderPinnacle(scrapy.Item):
    live_minute = scrapy.Field(
        input_processor=MapCompose(convert_to_live_minute),
        output_processor=TakeFirst())
    team_1_home_score = scrapy.Field(output_processor=TakeFirst())
    team_2_away_score = scrapy.Field(output_processor=TakeFirst())
    field = scrapy.Field(output_processor=TakeFirst())
    Date = scrapy.Field(output_processor=TakeFirst())
    team_1 = scrapy.Field(output_processor=TakeFirst())
    team_2 = scrapy.Field(output_processor=TakeFirst())
    Time = scrapy.Field(output_processor=TakeFirst())
    Match_Link = scrapy.Field(output_processor=TakeFirst())
    team_away = scrapy.Field(output_processor=TakeFirst())
    league_name = scrapy.Field(output_processor=TakeFirst())
    team_away_under_25 = scrapy.Field(output_processor=TakeFirst())
    team_away_under_50 = scrapy.Field(output_processor=TakeFirst())
    team_away_under_75 = scrapy.Field(output_processor=TakeFirst())
    team_away_under_100 = scrapy.Field(output_processor=TakeFirst())
    team_away_under_125 = scrapy.Field(output_processor=TakeFirst())
    team_away_under_150 = scrapy.Field(output_processor=TakeFirst())
    team_away_under_175 = scrapy.Field(output_processor=TakeFirst())
    team_away_under_200 = scrapy.Field(output_processor=TakeFirst())
    team_away_under_225 = scrapy.Field(output_processor=TakeFirst())
    team_away_under_250 = scrapy.Field(output_processor=TakeFirst())
    team_away_under_275 = scrapy.Field(output_processor=TakeFirst())
    team_away_under_300 = scrapy.Field(output_processor=TakeFirst())
    team_away_under_325 = scrapy.Field(output_processor=TakeFirst())
    team_away_under_350 = scrapy.Field(output_processor=TakeFirst())
    team_away_under_375 = scrapy.Field(output_processor=TakeFirst())
    team_away_under_400 = scrapy.Field(output_processor=TakeFirst())
    team_away_under_425 = scrapy.Field(output_processor=TakeFirst())
    team_away_under_450 = scrapy.Field(output_processor=TakeFirst())
    team_away_under_475 = scrapy.Field(output_processor=TakeFirst())
    team_away_under_500 = scrapy.Field(output_processor=TakeFirst())
    team_away_under_550 = scrapy.Field(output_processor=TakeFirst())
    team_away_under_650 = scrapy.Field(output_processor=TakeFirst())


class TotalTeamAwayOverPinnacle(scrapy.Item):
    live_minute = scrapy.Field(
        input_processor=MapCompose(convert_to_live_minute),
        output_processor=TakeFirst())
    team_1_home_score = scrapy.Field(output_processor=TakeFirst())
    team_2_away_score = scrapy.Field(output_processor=TakeFirst())
    field = scrapy.Field(output_processor=TakeFirst())
    Date = scrapy.Field(output_processor=TakeFirst())
    team_1 = scrapy.Field(output_processor=TakeFirst())
    team_2 = scrapy.Field(output_processor=TakeFirst())
    Time = scrapy.Field(output_processor=TakeFirst())
    Match_Link = scrapy.Field(output_processor=TakeFirst())
    league_name = scrapy.Field(output_processor=TakeFirst())
    team_away = scrapy.Field(output_processor=TakeFirst())
    team_away_over_25 = scrapy.Field(output_processor=TakeFirst())
    team_away_over_50 = scrapy.Field(output_processor=TakeFirst())
    team_away_over_75 = scrapy.Field(output_processor=TakeFirst())
    team_away_over_100 = scrapy.Field(output_processor=TakeFirst())
    team_away_over_125 = scrapy.Field(output_processor=TakeFirst())
    team_away_over_150 = scrapy.Field(output_processor=TakeFirst())
    team_away_over_175 = scrapy.Field(output_processor=TakeFirst())
    team_away_over_200 = scrapy.Field(output_processor=TakeFirst())
    team_away_over_225 = scrapy.Field(output_processor=TakeFirst())
    team_away_over_250 = scrapy.Field(output_processor=TakeFirst())
    team_away_over_275 = scrapy.Field(output_processor=TakeFirst())
    team_away_over_300 = scrapy.Field(output_processor=TakeFirst())
    team_away_over_325 = scrapy.Field(output_processor=TakeFirst())
    team_away_over_350 = scrapy.Field(output_processor=TakeFirst())
    team_away_over_375 = scrapy.Field(output_processor=TakeFirst())
    team_away_over_400 = scrapy.Field(output_processor=TakeFirst())
    team_away_over_425 = scrapy.Field(output_processor=TakeFirst())
    team_away_over_450 = scrapy.Field(output_processor=TakeFirst())
    team_away_over_475 = scrapy.Field(output_processor=TakeFirst())
    team_away_over_500 = scrapy.Field(output_processor=TakeFirst())
    team_away_over_550 = scrapy.Field(output_processor=TakeFirst())
    team_away_over_650 = scrapy.Field(output_processor=TakeFirst())


class MoneyLinePinnacle(scrapy.Item):
    live_minute = scrapy.Field(
        input_processor=MapCompose(convert_to_live_minute),
        output_processor=TakeFirst())
    team_1_home_score = scrapy.Field(output_processor=TakeFirst())
    team_2_away_score = scrapy.Field(output_processor=TakeFirst())
    field = scrapy.Field(output_processor=TakeFirst())
    draw_odd = scrapy.Field(output_processor=TakeFirst())
    league_name = scrapy.Field(output_processor=TakeFirst())
    handicap_3way_label = scrapy.Field(output_processor=TakeFirst())
    team_1 = scrapy.Field(output_processor=TakeFirst())
    team_2 = scrapy.Field(output_processor=TakeFirst())
    team_home_odd = scrapy.Field(output_processor=TakeFirst())
    team_away_odd = scrapy.Field(output_processor=TakeFirst())
    draw = scrapy.Field(output_processor=TakeFirst())
    Match_Link = scrapy.Field(output_processor=TakeFirst())
    Date = scrapy.Field(output_processor=TakeFirst())
    Time = scrapy.Field(output_processor=TakeFirst())


class TotalMatchBetOversPinnacle(scrapy.Item):
    live_minute = scrapy.Field(
        input_processor=MapCompose(convert_to_live_minute),
        output_processor=TakeFirst())
    team_1_home_score = scrapy.Field(output_processor=TakeFirst())
    team_2_away_score = scrapy.Field(output_processor=TakeFirst())
    field = scrapy.Field(output_processor=TakeFirst())
    Total_Over_25 = scrapy.Field(output_processor=TakeFirst())
    Total_Over_50 = scrapy.Field(output_processor=TakeFirst())
    Total_Over_75 = scrapy.Field(output_processor=TakeFirst())
    Total_Over_100 = scrapy.Field(output_processor=TakeFirst())
    Total_Over_125 = scrapy.Field(output_processor=TakeFirst())
    Total_Over_150 = scrapy.Field(output_processor=TakeFirst())
    Total_Over_175 = scrapy.Field(output_processor=TakeFirst())
    Total_Over_200 = scrapy.Field(output_processor=TakeFirst())
    Total_Over_225 = scrapy.Field(output_processor=TakeFirst())
    Total_Over_250 = scrapy.Field(output_processor=TakeFirst())
    Total_Over_275 = scrapy.Field(output_processor=TakeFirst())
    Total_Over_300 = scrapy.Field(output_processor=TakeFirst())
    Total_Over_325 = scrapy.Field(output_processor=TakeFirst())
    Total_Over_350 = scrapy.Field(output_processor=TakeFirst())
    Total_Over_375 = scrapy.Field(output_processor=TakeFirst())
    Total_Over_400 = scrapy.Field(output_processor=TakeFirst())
    Total_Over_425 = scrapy.Field(output_processor=TakeFirst())
    Total_Over_450 = scrapy.Field(output_processor=TakeFirst())
    Total_Over_475 = scrapy.Field(output_processor=TakeFirst())
    Total_Over_500 = scrapy.Field(output_processor=TakeFirst())
    Total_Over_525 = scrapy.Field(output_processor=TakeFirst())
    Total_Over_550 = scrapy.Field(output_processor=TakeFirst())
    Total_Over_575 = scrapy.Field(output_processor=TakeFirst())
    Total_Over_600 = scrapy.Field(output_processor=TakeFirst())
    Total_Over_650 = scrapy.Field(output_processor=TakeFirst())
    Total_Over_750 = scrapy.Field(output_processor=TakeFirst())
    Match_Link = scrapy.Field(output_processor=TakeFirst())
    league_name = scrapy.Field(output_processor=TakeFirst())
    team_1 = scrapy.Field(output_processor=TakeFirst())
    team_2 = scrapy.Field(output_processor=TakeFirst())
    Date = scrapy.Field(output_processor=TakeFirst())
    Time = scrapy.Field(output_processor=TakeFirst())


class TotalMatchBetUnderPinnacle(scrapy.Item):
    live_minute = scrapy.Field(
        input_processor=MapCompose(convert_to_live_minute),
        output_processor=TakeFirst())
    team_1_home_score = scrapy.Field(output_processor=TakeFirst())
    team_2_away_score = scrapy.Field(output_processor=TakeFirst())
    field = scrapy.Field(output_processor=TakeFirst())
    Total_Under_25 = scrapy.Field(output_processor=TakeFirst())
    Total_Under_50 = scrapy.Field(output_processor=TakeFirst())
    Total_Under_75 = scrapy.Field(output_processor=TakeFirst())
    Total_Under_100 = scrapy.Field(output_processor=TakeFirst())
    Total_Under_125 = scrapy.Field(output_processor=TakeFirst())
    Total_Under_150 = scrapy.Field(output_processor=TakeFirst())
    Total_Under_175 = scrapy.Field(output_processor=TakeFirst())
    Total_Under_200 = scrapy.Field(output_processor=TakeFirst())
    Total_Under_225 = scrapy.Field(output_processor=TakeFirst())
    Total_Under_250 = scrapy.Field(output_processor=TakeFirst())
    Total_Under_275 = scrapy.Field(output_processor=TakeFirst())
    Total_Under_300 = scrapy.Field(output_processor=TakeFirst())
    Total_Under_325 = scrapy.Field(output_processor=TakeFirst())
    Total_Under_350 = scrapy.Field(output_processor=TakeFirst())
    Total_Under_375 = scrapy.Field(output_processor=TakeFirst())
    Total_Under_400 = scrapy.Field(output_processor=TakeFirst())
    Total_Under_425 = scrapy.Field(output_processor=TakeFirst())
    Total_Under_450 = scrapy.Field(output_processor=TakeFirst())
    Total_Under_475 = scrapy.Field(output_processor=TakeFirst())
    Total_Under_500 = scrapy.Field(output_processor=TakeFirst())
    Total_Under_525 = scrapy.Field(output_processor=TakeFirst())
    Total_Under_550 = scrapy.Field(output_processor=TakeFirst())
    Total_Under_575 = scrapy.Field(output_processor=TakeFirst())
    Total_Under_600 = scrapy.Field(output_processor=TakeFirst())
    # Total_Under_625 = scrapy.Field(output_processor=TakeFirst())
    Total_Under_650 = scrapy.Field(output_processor=TakeFirst())
    # Total_Under_675 = scrapy.Field(output_processor=TakeFirst())
    # Total_Under_7 = scrapy.Field(output_processor=TakeFirst())
    Total_Under_750 = scrapy.Field(output_processor=TakeFirst())
    Match_Link = scrapy.Field(output_processor=TakeFirst())
    league_name = scrapy.Field(output_processor=TakeFirst())
    team_1 = scrapy.Field(output_processor=TakeFirst())
    team_2 = scrapy.Field(output_processor=TakeFirst())
    Date = scrapy.Field(output_processor=TakeFirst())
    Time = scrapy.Field(output_processor=TakeFirst())


class DoubleChangePinnacle(scrapy.Item):
    live_minute = scrapy.Field(
        input_processor=MapCompose(convert_to_live_minute),
        output_processor=TakeFirst())
    team_1_home_score = scrapy.Field(output_processor=TakeFirst())
    team_2_away_score = scrapy.Field(output_processor=TakeFirst())
    field = scrapy.Field(output_processor=TakeFirst())
    Date = scrapy.Field(output_processor=TakeFirst())
    Double_Change_1X = scrapy.Field(output_processor=TakeFirst())
    Double_Change_12 = scrapy.Field(output_processor=TakeFirst())
    Double_Change_X2 = scrapy.Field(output_processor=TakeFirst())
    Match_Link = scrapy.Field(output_processor=TakeFirst())
    league_name = scrapy.Field(output_processor=TakeFirst())
    team_1 = scrapy.Field(output_processor=TakeFirst())
    team_2 = scrapy.Field(output_processor=TakeFirst())
    Time = scrapy.Field(output_processor=TakeFirst())


class Handicap3WayPinnacle(scrapy.Item):
    live_minute = scrapy.Field(
        input_processor=MapCompose(convert_to_live_minute),
        output_processor=TakeFirst())
    team_1_home_score = scrapy.Field(output_processor=TakeFirst())
    team_2_away_score = scrapy.Field(output_processor=TakeFirst())
    Match_Link = scrapy.Field(output_processor=TakeFirst())
    team_1 = scrapy.Field(output_processor=TakeFirst())
    team_2 = scrapy.Field(output_processor=TakeFirst())
    Date = scrapy.Field(output_processor=TakeFirst())
    field = scrapy.Field(output_processor=TakeFirst())
    league_name = scrapy.Field(output_processor=TakeFirst())
    handicap_3way_label = scrapy.Field(input_processor=MapCompose(convert_to_numerus_3_way_handicap),
                                       output_processor=TakeFirst())
    handicap_3way_team_1 = scrapy.Field(output_processor=TakeFirst())
    handicap_3way_team_1_price = scrapy.Field(output_processor=TakeFirst())
    handicap_3way_draw = scrapy.Field(output_processor=TakeFirst())
    handicap_3way_draw_price = scrapy.Field(output_processor=TakeFirst())
    handicap_3way_team_2 = scrapy.Field(output_processor=TakeFirst())
    handicap_3way_team_2_price = scrapy.Field(output_processor=TakeFirst())
    # Time = scrapy.Field(output_processor=TakeFirst())


class Handicap2WayPinnacleHomeTeam(scrapy.Item):
    Match_Link = scrapy.Field(output_processor=TakeFirst())
    team_1 = scrapy.Field(output_processor=TakeFirst())
    team_2 = scrapy.Field(output_processor=TakeFirst())
    Date = scrapy.Field(output_processor=TakeFirst())
    field = scrapy.Field(output_processor=TakeFirst())
    league_name = scrapy.Field(output_processor=TakeFirst())
    handicap_2way_team_1 = scrapy.Field(output_processor=TakeFirst())
    handicap_2way_team_1_price = scrapy.Field(output_processor=TakeFirst())
    handicap_2way_team_2 = scrapy.Field(output_processor=TakeFirst())
    handicap_2way_team_2_price = scrapy.Field(output_processor=TakeFirst())
    handicap_2way_label = scrapy.Field(output_processor=TakeFirst())


class Handicap2WayPinnacleAwayTeam(scrapy.Item):
    Match_Link = scrapy.Field(output_processor=TakeFirst())
    team_1 = scrapy.Field(output_processor=TakeFirst())
    team_2 = scrapy.Field(output_processor=TakeFirst())
    Date = scrapy.Field(output_processor=TakeFirst())
    field = scrapy.Field(output_processor=TakeFirst())
    league_name = scrapy.Field(output_processor=TakeFirst())
    handicap_2way_team_1 = scrapy.Field(output_processor=TakeFirst())
    handicap_2way_team_1_price = scrapy.Field(output_processor=TakeFirst())
    handicap_2way_team_2 = scrapy.Field(output_processor=TakeFirst())
    handicap_2way_team_2_price = scrapy.Field(output_processor=TakeFirst())
    handicap_2way_label = scrapy.Field(output_processor=TakeFirst())


class BothTeamsToScorePinnacle(scrapy.Item):
    Match_Link = scrapy.Field(output_processor=TakeFirst())
    team_1 = scrapy.Field(output_processor=TakeFirst())
    team_2 = scrapy.Field(output_processor=TakeFirst())
    Date = scrapy.Field(output_processor=TakeFirst())
    field = scrapy.Field(output_processor=TakeFirst())
    league_name = scrapy.Field(output_processor=TakeFirst())
    both_teams_to_score_yes = scrapy.Field(output_processor=TakeFirst())
    both_teams_to_score_no = scrapy.Field(output_processor=TakeFirst())
    # price = scrapy.Field(output_processor=TakeFirst())


class RestOfTheMatch(scrapy.Item):
    Date = scrapy.Field(output_processor=TakeFirst())
    team_1 = scrapy.Field(output_processor=TakeFirst())
    team_2 = scrapy.Field(output_processor=TakeFirst())
    league_name = scrapy.Field(output_processor=TakeFirst())

    Match_Link = scrapy.Field(output_processor=TakeFirst())
    field = scrapy.Field(output_processor=TakeFirst())
    team_home_odd = scrapy.Field(output_processor=TakeFirst())
    team_away_odd = scrapy.Field(output_processor=TakeFirst())
    draw_odd = scrapy.Field(output_processor=TakeFirst())
    handicap_3way_label = scrapy.Field(output_processor=TakeFirst())
    # both_teams_to_score_yes = scrapy.Field(output_processor=TakeFirst())
    # both_teams_to_score_no = scrapy.Field(output_processor=TakeFirst())


