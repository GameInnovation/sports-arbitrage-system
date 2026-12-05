import scrapy
import time
from ..opap_football_live_items import DoubleChangeOpap, Handicap3WayOpap, TotalTeamAwayOverOpap, TotalTeamAwayUnderOpap, TotalTeamHomeOverOpap, \
    TotalTeamHomeUnderOpap, MoneyLineOpap, TotalMatchBetOversOpap, TotalMatchBetUnderOpap, Handicap2WayOpapHomeTeam, \
    Handicap2WayOpapAwayTeam, NoLiveDataOpap, BothTeamsToScoreOpap, RestOfTheMatch

from scrapy_selenium import SeleniumRequest
from scrapy import Selector
import json
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from scrapy.loader import ItemLoader
from selenium.common.exceptions import TimeoutException

dictionary_bet_over_opap = {}
dictionary_bet_under_opap = {}

dictionary_team_home_over_opap = {}
dictionary_team_home_under_opap = {}

dictionary_team_away_over_opap = {}
dictionary_team_away_under_opap = {}

dictionary_3_way_handicap_opap = {}
dictionary_double_chance_opap = {}
dictionary_money_line_opap = {}

dictionary_both_teams_to_score_opap = {}
dictionary_2_way_handicap_home_team_opap = {}
dictionary_2_way_handicap_away_team_opap = {}

dictionary_rest_of_the_match_opap = {}


def write_to_json(filename, data_dictionary):
    f = open(filename, 'w')
    f.write(json.dumps(data_dictionary))
    f.close()


print_number_opap = []

# class MySpider(scrapy.Spider):
#     custom_settings = {'CONCURRENT_REQUESTS', 1}


class OpapFootballLiveSelSpider(scrapy.Spider):
    name = 'opap_live_football_selenium'
    allowed_domains = ['pamestoixima.gr']
    def get_clean_number(self, number):
        return number.replace(" ", "")

    @classmethod
    def from_crawler(cls, crawler, *args, **kwargs):
        raise RuntimeError("Live collection is disabled in this portfolio archive.")

    def parse_football_live_list(self, response):
        time.sleep(6)
        driver = response.meta['driver']
        driver.set_window_size(1920, 5080)
        # Αλλάζει γλώσσα
        site_in_english = False
        try:
            if driver.find_element_by_xpath('(//div[text()="Sports"])[1]'):
                site_in_english = True
        except NoSuchElementException:
            pass

        try:
            if not site_in_english:
                btn_granazi = driver.find_element_by_xpath('(//div[@style="position: relative; flex: 1 1 auto;"])[1]')
                if btn_granazi:
                    driver.execute_script("arguments[0].click();", btn_granazi)
                    WebDriverWait(driver, 12).until(
                        EC.presence_of_element_located((By.XPATH, '(//div[@class="headerText"])[1]')))
                btn_greek = driver.find_element_by_xpath('(//div[@class="headerText"])[1]')
                if btn_greek:
                    driver.execute_script("arguments[0].click();", btn_greek)
                    WebDriverWait(driver, 12).until(
                        EC.presence_of_element_located((By.XPATH, '//div[@class="ta-FlexPane"][text()="English"]')))
                btn_english = driver.find_element_by_xpath('//div[@class="ta-FlexPane"][text()="English"]')
                if btn_english:
                    driver.execute_script("arguments[0].click();", btn_english)
                    WebDriverWait(driver, 12).until(EC.presence_of_element_located((By.XPATH, '//div[contains(text(), "Under")]')))
        except:
            print("could not change the language menu, site did not loaded properly")

        # ΕΔΩ ΑΝΟΙΓΟΥΜΕ ΟΛΕΣ ΤΙΣ ΚΑΡΤΕΛΕΣ ΤΩΝ LIVE..
        try:
            WebDriverWait(driver, 12).until(EC.presence_of_element_located((By.XPATH, '//div[@class="ta-headerTypeAndClassNamesContainer"]')))
        except TimeoutException:
            pass
        # Βελάκια καρτέλες Live
        elements = driver.find_elements_by_css_selector('div.EventListGroup.ta-collapsed  > div.ta-Button > '
                                                        'div.EventListGroupHeader>div>div[class*="ta-RotatableImage"]')

        for element in elements:
            if element:
                driver.execute_script("arguments[0].click();", element)
                time.sleep(0.9)
        resp = Selector(text=driver.page_source)
        position = 299 # ΑΥΤΗ Η ΜΕΤΑΒΛΗΤΗ ΚΑΘΟΤΙΖΕΙ ΤΗ ΘΕΣΗ ΤΗΣ ΚΑΡΤΕΛΑΣ ΜΕΣΑ ΣΤΟ DICTIONARY.
        # Διπλασιάζει τα πρώτα 2 elements των λιστών.
        events_links_list = []
        events = resp.xpath('//div[contains(@class, "EventListItem ta-Event")]/div[1]/div[1]/div[1]/div[1]/following::a/@href').getall()
        events_links_list.append(events[0])
        events_links_list.append(events[1])
        for link in events:
            try:
                int(int(link[-1]))
                events_links_list.append(link)
            except ValueError:
                pass
        s = 0
        for event in events_links_list:
            position = position + 1
            time.sleep(2)
            match_link = f"https://www.pamestoixima.gr{events_links_list[s]}"
            s += 1
            yield SeleniumRequest(url=match_link, callback=self.parse_inside_match, wait_time=80, dont_filter=True,
                                  meta={"Match_Link": match_link, "position": position},
                                  )

    def parse_inside_match(self, response):
        time.sleep(9)
        driver = response.meta['driver']
        position = response.meta["position"]
        match_link = driver.current_url
        resp_btn_english = Selector(text=driver.page_source)
        loader_money_line_opap = ItemLoader(item=MoneyLineOpap(), selector=resp_btn_english, response=response)
        loader_double_change = ItemLoader(item=DoubleChangeOpap(), selector=resp_btn_english, response=response)
        loader_betover_opap = ItemLoader(item=TotalMatchBetOversOpap(), selector=resp_btn_english, response=response)
        loader_betunder_opap = ItemLoader(item=TotalMatchBetUnderOpap(), selector=resp_btn_english, response=response)
        loader_total_team_home_over = ItemLoader(item=TotalTeamHomeOverOpap(), selector=resp_btn_english, response=response)
        loader_total_team_home_under = ItemLoader(item=TotalTeamHomeUnderOpap(), selector=resp_btn_english, response=response)
        loader_total_team_away_over = ItemLoader(item=TotalTeamAwayOverOpap(), selector=resp_btn_english, response=response)
        loader_total_team_away_under = ItemLoader(item=TotalTeamAwayUnderOpap(), selector=resp_btn_english, response=response)
        loader_handicap_3way_opap = ItemLoader(item=Handicap3WayOpap(), selector=resp_btn_english, response=response)
        loader_no_live_data = ItemLoader(item=NoLiveDataOpap(), selector=resp_btn_english, response=response)
        loader_handicap_2way_opap_team_home = ItemLoader(item=Handicap2WayOpapHomeTeam(), selector=resp_btn_english, response=response)
        loader_handicap_2way_opap_team_away = ItemLoader(item=Handicap2WayOpapAwayTeam(), selector=resp_btn_english, response=response)
        loader_both_teams_to_score = ItemLoader(item=BothTeamsToScoreOpap(), selector=resp_btn_english, response=response)
        loader_rest_of_the_match_opap = ItemLoader(item=RestOfTheMatch(), selector=resp_btn_english, response=response)

        if resp_btn_english.xpath('(//div[@style="display: flex; padding: 6px 2px;"]/div/div/div/div/div/div/text())[1]'):
            team_1_name = resp_btn_english.xpath('(//div[@style="display: flex; padding: 6px 2px;"]/div/div/div/div/div/div/text())[1]').get().replace(
                '\u200b', '')  # .replace('\n', '') # .replace(' ', '')
            loader_no_live_data.add_value("team_1", team_1_name)
        if resp_btn_english.xpath('(//div[@style="display: flex; padding: 6px 2px;"]/div/div/div/div/div/div/text())[3]'):
            team_2_name = resp_btn_english.xpath('(//div[@style="display: flex; padding: 6px 2px;"]/div/div/div/div/div/div/text())[3]').get().replace(
                 '\u200b', '')  # .replace('\n', '') # .replace(' ', '')
            loader_no_live_data.add_value("team_2", team_2_name)

        league_name1 = resp_btn_english.xpath('//div[@class="ta-FlexPane ta-Breadcrumbs"]/a[4]/text()').get()
        league_name2 = resp_btn_english.xpath('//div[@class="ta-FlexPane ta-Breadcrumbs"]/a[5]/text()').get()

        league_name = f'{league_name1} {league_name2}'

        # Απο ΕΔΩ Φορτώνεις πρώτα τα σταθερά data του Αγώνα..
        # ΑΠΟ OPAP ΔΕΝ ΦΟΡΩΟΝΩ ΤΟ SCORE ΛΟΓΩ ΑΣΥΜΒΑΤΟΤΗΤΑΣ..
        # loader_no_live_data.add_value("Date", date)
        loader_no_live_data.add_value("league_name", league_name)
        loader_no_live_data.add_value("Match_Link", match_link)

        # ΕΔΩ ΦΟΡΤΩΝΕΙΣ ΤΗΝ ΤΑΜΠΕΛΑ ΤΟΥ ΚΑΘΕ LOADER
        loader_betover_opap.add_value("field", 'TOTAL BET OVER OPAP')
        loader_betunder_opap.add_value("field", 'TOTAL BET UNDER OPAP')
        loader_money_line_opap.add_value("field", 'MONEY LINE OPAP')
        loader_double_change.add_value("field", 'DOUBLE CHANCE OPAP')
        loader_total_team_home_over.add_value("field", 'TOTAL HOME TEAM OVER OPAP')
        loader_total_team_home_under.add_value("field", 'TOTAL HOME TEAM UNDER OPAP')
        loader_total_team_away_over.add_value("field", 'TOTAL AWAY TEAM OVER OPAP')
        loader_total_team_away_under.add_value("field", 'TOTAL AWAY TEAM UNDER OPAP')
        loader_handicap_3way_opap.add_value("field", '3 WAY HANDICAP OPAP')
        loader_handicap_2way_opap_team_home.add_value("field", '2 WAY HANDICAP OPAP')
        loader_handicap_2way_opap_team_away.add_value("field", '2 WAY HANDICAP OPAP')
        loader_both_teams_to_score.add_value("field", 'BOTH TEAMS TO SCORE OPAP')
        loader_rest_of_the_match_opap.add_value("field", 'TO WIN THE REST OF THE MATCH OPAP')

        # ΕΔΩ ΦΟΡΤΩΝΕΙΣ τον NO LIVE LOADER
        no_live_data_opap = loader_no_live_data.load_item()

        # ΔΕΝ ΥΠΑΡΧΕΙ ΣΤΟ PINNACLE.. Το DATE ΚΑΙ TO LEAGUE NAME ΕΙΝΑΙ LOADERS. ΣΤΟ PINNACLE ΕΙΝΑΙ ΤΙΜΕΣ XPATH.GET('')
        # Με αυτό το try πατάμε και ανοίγουμε την Καρτέλα Home_Team_OVER_UNDER..
        try:
            element = driver.find_element_by_xpath('//div[@class="AggregatedMarket ta-MarketType-160"]/div/div/div/div'
                                                   '[contains(@style, "rotate(180deg)")]')
            if element:
                driver.execute_script("arguments[0].click();", element)
                time.sleep(0.9)
        except:
            print("BET OVER_UNDER For Home Team Doesn Exist.")

        # Με αυτό το try πατάμε και ανοίγουμε την Καρτέλα Away_Team_OVER_UNDER..
        try:
            element = driver.find_element_by_xpath('//div[@class="AggregatedMarket ta-MarketType-161"]/div/div/div/div'
                                                   '[contains(@style, "rotate(180deg)")]')
            if element:
                driver.execute_script("arguments[0].click();", element)
                time.sleep(0.9)
        except:
            print("BET OVER_Under For Away Team Doesn Exist.")

        # Με αυτό το try πατάμε και ανοίγουμε την Καρτέλα Double_Chance....
        try:
            element = driver.find_element_by_xpath('//div[@class="AggregatedMarket ta-MarketType-2"]/div/div/div/div'
                                                   '[contains(@style, "rotate(180deg)")]')
            if element:
                driver.execute_script("arguments[0].click();", element)
                time.sleep(0.9)
        except:
            print("BET OVER_Under For Away Team Does not Exist.")

        # Με αυτό το try πατάμε και ανοίγουμε τις Καρτέλες 3_way_Handicap....
        try:
            elements = driver.find_elements_by_xpath('//div[@class="AggregatedMarket ta-MarketType-4"]/div/div/div/div'
                                                     '[contains(@style, "rotate(180deg)")]')
            if elements:
                for element in elements:
                    driver.execute_script("arguments[0].click();", element)
                    time.sleep(0.9)
        except:
            print("BET OVER_Under For Away Team Does not Exist.")

        # Με αυτό το try ανοίγουμε την καρτέλα Rest Of The Match...
        try:
            rest_of_the_match_card = driver.find_element_by_xpath('//div[contains(text(), "To Win The Rest Of The Match")]')
            if rest_of_the_match_card:
                driver.execute_script("arguments[0].click();", rest_of_the_match_card)
        except NoSuchElementException:
            print("Rest Of The Match doesnt exist in this match")
        time.sleep(0.5)

        resp_btn = Selector(text=driver.page_source)

        # Αυτά είναι τα bet_total_over_under_odds.
        # bet_over_no_live_opap = loader_betover_opap.load_item()
        # bet_under_no_live_opap = loader_betunder_opap.load_item()
        # bet_over_no_live_opap.update(no_live_data_opap)
        # bet_under_no_live_opap.update(no_live_data_opap)
        #
        # all_betovers_betunders_opap = resp_btn.xpath('//div[@class="headerText" and text()="Total Goals"]/following::'
        #                                              'div[1]/div/div[2]/div/div/div/div[contains(@class, "ta-FlexPane")]')
        #
        # for bet_over_under_opap in all_betovers_betunders_opap:
        #     loader_betover_opap2 = ItemLoader(item=TotalMatchBetOversOpap(), selector=bet_over_under_opap, response=response)
        #     loader_betunder_opap2 = ItemLoader(item=TotalMatchBetUnderOpap(), selector=bet_over_under_opap, response=response)
        #     label1 = bet_over_under_opap.xpath('.//div/div[contains(@style, "text-overflow")]/text()').get()
        #     label2 = bet_over_under_opap.xpath('.//div/div[3]/text()').get()
        #     label = f'{label1} {label2}'
        #     price = bet_over_under_opap.xpath('.//div[3]/div/div/text()').get()
        #     if label == "Over 0.25":
        #         loader_betover_opap2.add_value("Total_Over_25", price)
        #     elif label == "Under 0.25":
        #         loader_betunder_opap2.add_value("Total_Under_25", price)
        #     elif label == "Over 0.5":
        #         loader_betover_opap2.add_value("Total_Over_50", price)
        #     elif label == "Under 0.5":
        #         loader_betunder_opap2.add_value("Total_Under_50", price)
        #     elif label == "Over 0.75":
        #         loader_betover_opap2.add_value("Total_Over_75", price)
        #     elif label == "Under 0.75":
        #         loader_betunder_opap2.add_value("Total_Under_75", price)
        #     elif label == "Over 1":
        #         loader_betover_opap2.add_value("Total_Over_100", price)
        #     elif label == "Under 1":
        #         loader_betunder_opap2.add_value("Total_Under_100", price)
        #     elif label == "Over 1.25":
        #         loader_betover_opap2.add_xpath("Total_Over_125", price)
        #     elif label == "Under 1.25":
        #         loader_betunder_opap2.add_value("Total_Under_125", price)
        #     elif label == "Over 1.5":
        #         loader_betover_opap2.add_xpath("Total_Over_150", price)
        #     elif label == "Under 1.5":
        #         loader_betunder_opap2.add_value("Total_Under_150", price)
        #     elif label == "Over 1.75":
        #         loader_betover_opap2.add_xpath("Total_Over_175", price)
        #     elif label == "Under 1.75":
        #         loader_betunder_opap2.add_value("Total_Under_175", price)
        #     elif label == "Over 2":
        #         loader_betover_opap2.add_xpath("Total_Over_200", price)
        #     elif label == "Under 2":
        #         loader_betunder_opap2.add_value("Total_Under_200", price)
        #     elif label == "Over 2.25":
        #         loader_betover_opap2.add_xpath("Total_Over_225", price)
        #     elif label == "Under 2.25":
        #         loader_betunder_opap2.add_value("Total_Under_225", price)
        #     elif label == "Over 2.5":
        #         loader_betover_opap2.add_xpath("Total_Over_250", price)
        #     elif label == "Under 2.5":
        #         loader_betunder_opap2.add_value("Total_Under_250", price)
        #     elif label == "Over 2.75":
        #         loader_betover_opap2.add_xpath("Total_Over_275", price)
        #     elif label == "Under 2.75":
        #         loader_betunder_opap2.add_value("Total_Under_275", price)
        #     elif label == "Over 3":
        #         loader_betover_opap2.add_xpath("Total_Over_300", price)
        #     elif label == "Under 3":
        #         loader_betunder_opap2.add_value("Total_Under_300", price)
        #     elif label == "Over 3.25":
        #         loader_betover_opap2.add_xpath("Total_Over_325", price)
        #     elif label == "Under 3.25":
        #         loader_betunder_opap2.add_value("Total_Under_325", price)
        #     elif label == "Over 3.5":
        #         loader_betover_opap2.add_xpath("Total_Over_350", price)
        #     elif label == "Under 3.5":
        #         loader_betunder_opap2.add_value("Total_Under_350", price)
        #     elif label == "Over 3.75":
        #         loader_betover_opap2.add_xpath("Total_Over_375", price)
        #     elif label == "Under 3.75":
        #         loader_betunder_opap2.add_value("Total_Under_375", price)
        #     elif label == "Over 4":
        #         loader_betover_opap2.add_xpath("Total_Over_400", price)
        #     elif label == "Under 4":
        #         loader_betunder_opap2.add_value("Total_Under_400", price)
        #     elif label == "Over 4.25":
        #         loader_betover_opap2.add_xpath("Total_Over_425", price)
        #     elif label == "Under 4.25":
        #         loader_betunder_opap2.add_value("Total_Under_425", price)
        #     elif label == "Over 4.5":
        #         loader_betover_opap2.add_xpath("Total_Over_450", price)
        #     elif label == "Under 4.5":
        #         loader_betunder_opap2.add_value("Total_Under_450", price)
        #     elif label == "Over 4.75":
        #         loader_betover_opap2.add_xpath("Total_Over_475", price)
        #     elif label == "Under 4.75":
        #         loader_betunder_opap2.add_value("Total_Under_475", price)
        #     elif label == "Over 5":
        #         loader_betover_opap2.add_xpath("Total_Over_500", price)
        #     elif label == "Under 5":
        #         loader_betunder_opap2.add_value("Total_Under_500", price)
        #     elif label == "Over 5.25":
        #         loader_betover_opap2.add_xpath("Total_Over_525", price)
        #     elif label == "Under 5.25":
        #         loader_betunder_opap2.add_value("Total_Under_525", price)
        #     elif label == "Over 5.5":
        #         loader_betover_opap2.add_xpath("Total_Over_550", price)
        #     elif label == "Under 5.5":
        #         loader_betunder_opap2.add_value("Total_Under_550", price)
        #     elif label == "Over 5.75":
        #         loader_betover_opap2.add_xpath("Total_Over_575", price)
        #     elif label == "Under 5.75":
        #         loader_betunder_opap2.add_value("Total_Under_575", price)
        #     elif label == "Over 6":
        #         loader_betover_opap2.add_xpath("Total_Over_600", price)
        #     elif label == "Under 6":
        #         loader_betunder_opap2.add_value("Total_Under_600", price)
        #     elif label == "Over 6.5":
        #         loader_betover_opap2.add_xpath("Total_Over_650", price)
        #     elif label == "Under 6.5":
        #         loader_betunder_opap2.add_value("Total_Under_650", price)
        #     elif label == "Over 7.5":
        #         loader_betover_opap2.add_xpath("Total_Over_750", price)
        #     elif label == "Under 7.5":
        #         loader_betunder_opap2.add_value("Total_Under_750", price)
        #     elif label == "Over 8.5":
        #         loader_betover_opap2.add_xpath("Total_Over_850", price)
        #     elif label == "Under 8.5":
        #         loader_betunder_opap2.add_value("Total_Under_850", price)
        #     elif label == "Over 9.5":
        #         loader_betover_opap2.add_xpath("Total_Over_950", price)
        #     elif label == "Under 9.5":
        #         loader_betunder_opap2.add_value("Total_Under_950", price)
        #     loader_betover_live_data = loader_betover_opap2.load_item()
        #     loader_betunder_live_data = loader_betunder_opap2.load_item()
        #     bet_over_no_live_opap.update(loader_betover_live_data)
        #     bet_under_no_live_opap.update(loader_betunder_live_data)
        # # yield calculator.bet_over_arb_finder_opap(position, bet_over_no_live_opap)
        # # yield calculator.bet_under_arb_finder_opap(position, bet_under_no_live_opap)
        # dictionary_bet_over_opap[position] = dict(bet_over_no_live_opap)
        # dictionary_bet_under_opap[position] = dict(bet_under_no_live_opap)
        # # yield write_to_json(r"temp_json_files\opap_json_temps\dictionary_bet_over_opap.json", dictionary_bet_over_opap)

        # # yield write_to_json(r"temp_json_files\opap_json_temps\dictionary_bet_under_opap.json", dictionary_bet_under_opap)

        # yield bet_over_no_live_opap
        # yield bet_under_no_live_opap
        #
        # # ΤΟ FOR LOOP ΤΩΝ BETOVER-UNDER Των ομάδων Home Away.
        # # Αυτά είναι τα bet_home_over_under_odds.
        # team_home_over_no_live_opap = loader_total_team_home_over.load_item()
        # team_home_under_no_live_opap = loader_total_team_home_under.load_item()
        # team_home_over_no_live_opap.update(no_live_data_opap)
        # team_home_under_no_live_opap.update(no_live_data_opap)
        # # HOME ΟΜΑΔΑ..
        # all_bet_over_under_for_team_home = resp_btn.xpath('//div[@class="AggregatedMarket ta-MarketType-160"]/div/div[2]/div/div[2]/div/div/'
        #                                                   'div/div[contains(@class, "ta-FlexPane")]')
        # for bet_over_under in all_bet_over_under_for_team_home:
        #     loader_total_team_home_over_opap2 = ItemLoader(item=TotalTeamHomeOverOpap(), selector=bet_over_under, response=response)
        #     loader_total_team_home_under_opap2 = ItemLoader(item=TotalTeamHomeUnderOpap(), selector=bet_over_under, response=response)
        #     label1 = bet_over_under.xpath('.//div/div[contains(@style, "text-overflow")]/text()').get()
        #     label2 = bet_over_under.xpath('.//div/div[3]/text()').get()
        #     label = f'{label1} {label2}'
        #     price = bet_over_under.xpath('.//div[3]/div/div/text()').get()
        #     if label == "Over 0.25":
        #         loader_total_team_home_over_opap2.add_value('team_home', team_1_name)
        #         loader_total_team_home_over_opap2.add_value('team_home_over_25', price)
        #     elif label == "Under 0.25":
        #         loader_total_team_home_under_opap2.add_value('team_home', team_1_name)
        #         loader_total_team_home_under_opap2.add_value('team_home_under_25', price)
        #     elif label == "Over 0.5":
        #         loader_total_team_home_over_opap2.add_value('team_home', team_1_name)
        #         loader_total_team_home_over_opap2.add_value('team_home_over_50', price)
        #     elif label == "Under 0.5":
        #         loader_total_team_home_under_opap2.add_value('team_home', team_1_name)
        #         loader_total_team_home_under_opap2.add_value('team_home_under_50', price)
        #     elif label == "Over 0.75":
        #         loader_total_team_home_over_opap2.add_value('team_home', team_1_name)
        #         loader_total_team_home_over_opap2.add_value('team_home_over_75', price)
        #     elif label == "Under 0.75":
        #         loader_total_team_home_under_opap2.add_value('team_home', team_1_name)
        #         loader_total_team_home_under_opap2.add_value('team_home_under_75', price)
        #     elif label == "Over 1":
        #         loader_total_team_home_over_opap2.add_value('team_home', team_1_name)
        #         loader_total_team_home_over_opap2.add_value('team_home_over_100', price)
        #     elif label == "Under 1":
        #         loader_total_team_home_under_opap2.add_value('team_home', team_1_name)
        #         loader_total_team_home_under_opap2.add_value('team_home_under_100', price)
        #     elif label == "Over 1.25":
        #         loader_total_team_home_over_opap2.add_value('team_home', team_1_name)
        #         loader_total_team_home_over_opap2.add_value('team_home_over_125', price)
        #     elif label == "Under 1.25":
        #         loader_total_team_home_under_opap2.add_value('team_home', team_1_name)
        #         loader_total_team_home_under_opap2.add_value('team_home_under_125', price)
        #     elif label == "Over 1.5":
        #         loader_total_team_home_over_opap2.add_value('team_home', team_1_name)
        #         loader_total_team_home_over_opap2.add_value('team_home_over_150', price)
        #     elif label == "Under 1.5":
        #         loader_total_team_home_under_opap2.add_value('team_home', team_1_name)
        #         loader_total_team_home_under_opap2.add_value('team_home_under_150', price)
        #     elif label == "Over 1.75":
        #         loader_total_team_home_over_opap2.add_value('team_home', team_1_name)
        #         loader_total_team_home_over_opap2.add_value('team_home_over_175', price)
        #     elif label == "Under 1.75":
        #         loader_total_team_home_under_opap2.add_value('team_home', team_1_name)
        #         loader_total_team_home_under_opap2.add_value('team_home_under_175', price)
        #     elif label == "Over 2":
        #         loader_total_team_home_over_opap2.add_value('team_home', team_1_name)
        #         loader_total_team_home_over_opap2.add_value('team_home_over_200', price)
        #     elif label == "Under 2":
        #         loader_total_team_home_under_opap2.add_value('team_home', team_1_name)
        #         loader_total_team_home_under_opap2.add_value('team_home_under_200', price)
        #     elif label == "Over 2.25":
        #         loader_total_team_home_over_opap2.add_value('team_home', team_1_name)
        #         loader_total_team_home_over_opap2.add_value('team_home_over_225', price)
        #     elif label == "Under 2.25":
        #         loader_total_team_home_under_opap2.add_value('team_home', team_1_name)
        #         loader_total_team_home_under_opap2.add_value('team_home_under_225', price)
        #     elif label == "Over 2.5":
        #         loader_total_team_home_over_opap2.add_value('team_home', team_1_name)
        #         loader_total_team_home_over_opap2.add_value('team_home_over_250', price)
        #     elif label == "Under 2.5":
        #         loader_total_team_home_under_opap2.add_value('team_home', team_1_name)
        #         loader_total_team_home_under_opap2.add_value('team_home_under_250', price)
        #     elif label == "Over 2.75":
        #         loader_total_team_home_over_opap2.add_value('team_home', team_1_name)
        #         loader_total_team_home_over_opap2.add_value('team_home_over_275', price)
        #     elif label == "Under 2.75":
        #         loader_total_team_home_under_opap2.add_value('team_home', team_1_name)
        #         loader_total_team_home_under_opap2.add_value('team_home_under_275', price)
        #     elif label == "Over 3":
        #         loader_total_team_home_over_opap2.add_value('team_home', team_1_name)
        #         loader_total_team_home_over_opap2.add_value('team_home_over_300', price)
        #     elif label == "Under 3":
        #         loader_total_team_home_under_opap2.add_value('team_home', team_1_name)
        #         loader_total_team_home_under_opap2.add_value('team_home_under_300', price)
        #     elif label == "Over 3.25":
        #         loader_total_team_home_over_opap2.add_value('team_home', team_1_name)
        #         loader_total_team_home_over_opap2.add_value('team_home_over_325', price)
        #     elif label == "Under 3.25":
        #         loader_total_team_home_under_opap2.add_value('team_home', team_1_name)
        #         loader_total_team_home_under_opap2.add_value('team_home_under_325', price)
        #     elif label == "Over 3.5":
        #         loader_total_team_home_over_opap2.add_value('team_home', team_1_name)
        #         loader_total_team_home_over_opap2.add_value('team_home_over_350', price)
        #     elif label == "Under 3.5":
        #         loader_total_team_home_under_opap2.add_value('team_home', team_1_name)
        #         loader_total_team_home_under_opap2.add_value('team_home_under_350', price)
        #     elif label == "Over 3.75":
        #         loader_total_team_home_over_opap2.add_value('team_home', team_1_name)
        #         loader_total_team_home_over_opap2.add_value('team_home_over_375', price)
        #     elif label == "Under 3.75":
        #         loader_total_team_home_under_opap2.add_value('team_home', team_1_name)
        #         loader_total_team_home_under_opap2.add_value('team_home_under_375', price)
        #     elif label == "Over 4":
        #         loader_total_team_home_over_opap2.add_value('team_home', team_1_name)
        #         loader_total_team_home_over_opap2.add_value('team_home_over_400', price)
        #     elif label == "Under 4":
        #         loader_total_team_home_under_opap2.add_value('team_home', team_1_name)
        #         loader_total_team_home_under_opap2.add_value('team_home_under_400', price)
        #     elif label == "Over 4.25":
        #         loader_total_team_home_over_opap2.add_value('team_home', team_1_name)
        #         loader_total_team_home_over_opap2.add_value('team_home_over_425', price)
        #     elif label == "Under 4.25":
        #         loader_total_team_home_under_opap2.add_value('team_home', team_1_name)
        #         loader_total_team_home_under_opap2.add_value('team_home_under_425', price)
        #     elif label == "Over 4.5":
        #         loader_total_team_home_over_opap2.add_value('team_home', team_1_name)
        #         loader_total_team_home_over_opap2.add_value('team_home_over_450', price)
        #     elif label == "Under 4.5":
        #         loader_total_team_home_under_opap2.add_value('team_home', team_1_name)
        #         loader_total_team_home_under_opap2.add_value('team_home_under_450', price)
        #     elif label == "Over 4.75":
        #         loader_total_team_home_over_opap2.add_value('team_home', team_1_name)
        #         loader_total_team_home_over_opap2.add_value('team_home_over_475', price)
        #     elif label == "Under 4.75":
        #         loader_total_team_home_under_opap2.add_value('team_home', team_1_name)
        #         loader_total_team_home_under_opap2.add_value('team_home_under_475', price)
        #     elif label == "Over 5":
        #         loader_total_team_home_over_opap2.add_value('team_home', team_1_name)
        #         loader_total_team_home_over_opap2.add_value('team_home_over_500', price)
        #     elif label == "Under 5":
        #         loader_total_team_home_under_opap2.add_value('team_home', team_1_name)
        #         loader_total_team_home_under_opap2.add_value('team_home_under_500', price)
        #     elif label == "Over 5.5":
        #         loader_total_team_home_over_opap2.add_value('team_home', team_1_name)
        #         loader_total_team_home_over_opap2.add_value('team_home_over_550', price)
        #     elif label == "Under 5.5":
        #         loader_total_team_home_under_opap2.add_value('team_home', team_1_name)
        #         loader_total_team_home_under_opap2.add_value('team_home_under_550', price)
        #     total_team_home_over_live_data = loader_total_team_home_over_opap2.load_item()
        #     total_team_home_under_live_data = loader_total_team_home_under_opap2.load_item()
        #     team_home_over_no_live_opap.update(total_team_home_over_live_data)
        #     team_home_under_no_live_opap.update(total_team_home_under_live_data)
        # # yield calculator.team_home_bet_over_arb_finder_opap(position, team_home_over_no_live_opap)
        # # yield calculator.team_home_bet_under_arb_finder_opap(position, team_home_under_no_live_opap)
        # dictionary_team_home_over_opap[position] = dict(team_home_over_no_live_opap)
        # dictionary_team_home_under_opap[position] = dict(team_home_under_no_live_opap)
        # # yield write_to_json(r"temp_json_files\opap_json_temps\dictionary_team_home_over_opap.json", dictionary_team_home_over_opap)

        # # yield write_to_json(r"temp_json_files\opap_json_temps\dictionary_team_home_under_opap.json", dictionary_team_home_under_opap)

        # yield team_home_over_no_live_opap
        # yield team_home_under_no_live_opap
        #
        # # To FOR LOOP της team AWAY
        # all_bet_over_under_for_team_away = resp_btn.xpath('//div[@class="AggregatedMarket ta-MarketType-161"]/div/div[2]/div/div[2]/div/div/div/div'
        #                                                   '[contains(@class, "ta-FlexPane")]')
        #
        # team_away_over_no_live_opap = loader_total_team_away_over.load_item()
        # team_away_under_no_live_opap = loader_total_team_away_under.load_item()
        # team_away_over_no_live_opap.update(no_live_data_opap)
        # team_away_under_no_live_opap.update(no_live_data_opap)
        #
        # for bet_over_under in all_bet_over_under_for_team_away:
        #     loader_total_team_away_over_opap2 = ItemLoader(item=TotalTeamAwayOverOpap(), selector=bet_over_under, response=response)
        #     loader_total_team_away_under_opap2 = ItemLoader(item=TotalTeamAwayUnderOpap(), selector=bet_over_under, response=response)
        #     label1 = bet_over_under.xpath('.//div/div[contains(@style, "text-overflow")]/text()').get()
        #     label2 = bet_over_under.xpath('.//div/div[3]/text()').get()
        #     label = f'{label1} {label2}'
        #     price = bet_over_under.xpath('.//div[3]/div/div/text()').get()
        #     if label == "Over 0.25":
        #         loader_total_team_away_over_opap2.add_value('team_away', team_2_name)
        #         loader_total_team_away_over_opap2.add_value('team_away_over_25', price)
        #     elif label == "Under 0.25":
        #         loader_total_team_away_under_opap2.add_value('team_away', team_2_name)
        #         loader_total_team_away_under_opap2.add_value('team_away_under_25', price)
        #     elif label == "Over 0.5":
        #         loader_total_team_away_over_opap2.add_value('team_away', team_2_name)
        #         loader_total_team_away_over_opap2.add_value('team_away_over_50', price)
        #     elif label == "Under 0.5":
        #         loader_total_team_away_under_opap2.add_value('team_away', team_2_name)
        #         loader_total_team_away_under_opap2.add_value('team_away_under_50', price)
        #     elif label == "Over 0.75":
        #         loader_total_team_away_over_opap2.add_value('team_away', team_2_name)
        #         loader_total_team_away_over_opap2.add_value('team_away_over_75', price)
        #     elif label == "Under 0.75":
        #         loader_total_team_away_under_opap2.add_value('team_away', team_2_name)
        #         loader_total_team_away_under_opap2.add_value('team_away_under_75', price)
        #     elif label == "Over 1":
        #         loader_total_team_away_over_opap2.add_value('team_away', team_2_name)
        #         loader_total_team_away_over_opap2.add_value('team_away_over_100', price)
        #     elif label == "Under 1":
        #         loader_total_team_away_under_opap2.add_value('team_away', team_2_name)
        #         loader_total_team_away_under_opap2.add_value('team_away_under_100', price)
        #     elif label == "Over 1.25":
        #         loader_total_team_away_over_opap2.add_value('team_away', team_2_name)
        #         loader_total_team_away_over_opap2.add_value('team_away_over_125', price)
        #     elif label == "Under 1.25":
        #         loader_total_team_away_under_opap2.add_value('team_away', team_2_name)
        #         loader_total_team_away_under_opap2.add_value('team_away_under_125', price)
        #     elif label == "Over 1.5":
        #         loader_total_team_away_over_opap2.add_value('team_away', team_2_name)
        #         loader_total_team_away_over_opap2.add_value('team_away_over_150', price)
        #     elif label == "Under 1.5":
        #         loader_total_team_away_under_opap2.add_value('team_away', team_2_name)
        #         loader_total_team_away_under_opap2.add_value('team_away_under_150', price)
        #     elif label == "Over 1.75":
        #         loader_total_team_away_over_opap2.add_value('team_away', team_2_name)
        #         loader_total_team_away_over_opap2.add_value('team_away_over_175', price)
        #     elif label == "Under 1.75":
        #         loader_total_team_away_under_opap2.add_value('team_away', team_2_name)
        #         loader_total_team_away_under_opap2.add_value('team_away_under_175', price)
        #     elif label == "Over 2":
        #         loader_total_team_away_over_opap2.add_value('team_away', team_2_name)
        #         loader_total_team_away_over_opap2.add_value('team_away_over_200', price)
        #     elif label == "Under 2":
        #         loader_total_team_away_under_opap2.add_value('team_away', team_2_name)
        #         loader_total_team_away_under_opap2.add_value('team_away_under_200', price)
        #     elif label == "Over 2.25":
        #         loader_total_team_away_over_opap2.add_value('team_away', team_2_name)
        #         loader_total_team_away_over_opap2.add_value('team_away_over_225', price)
        #     elif label == "Under 2.25":
        #         loader_total_team_away_under_opap2.add_value('team_away', team_2_name)
        #         loader_total_team_away_under_opap2.add_value('team_away_under_225', price)
        #     elif label == "Over 2.5":
        #         loader_total_team_away_over_opap2.add_value('team_away', team_2_name)
        #         loader_total_team_away_over_opap2.add_value('team_away_over_250', price)
        #     elif label == "Under 2.5":
        #         loader_total_team_away_under_opap2.add_value('team_away', team_2_name)
        #         loader_total_team_away_under_opap2.add_value('team_away_under_250', price)
        #     elif label == "Over 2.75":
        #         loader_total_team_away_over_opap2.add_value('team_away', team_2_name)
        #         loader_total_team_away_over_opap2.add_value('team_away_over_275', price)
        #     elif label == "Under 2.75":
        #         loader_total_team_away_under_opap2.add_value('team_away', team_2_name)
        #         loader_total_team_away_under_opap2.add_value('team_away_under_275', price)
        #     elif label == "Over 3":
        #         loader_total_team_away_over_opap2.add_value('team_away', team_2_name)
        #         loader_total_team_away_over_opap2.add_value('team_away_over_300', price)
        #     elif label == "Under 3":
        #         loader_total_team_away_under_opap2.add_value('team_away', team_2_name)
        #         loader_total_team_away_under_opap2.add_value('team_away_under_300', price)
        #     elif label == "Over 3.25":
        #         loader_total_team_away_over_opap2.add_value('team_away', team_2_name)
        #         loader_total_team_away_over_opap2.add_value('team_away_over_325', price)
        #     elif label == "Under 3.25":
        #         loader_total_team_away_under_opap2.add_value('team_away', team_2_name)
        #         loader_total_team_away_under_opap2.add_value('team_away_under_325', price)
        #     elif label == "Over 3.5":
        #         loader_total_team_away_over_opap2.add_value('team_away', team_2_name)
        #         loader_total_team_away_over_opap2.add_value('team_away_over_350', price)
        #     elif label == "Under 3.5":
        #         loader_total_team_away_under_opap2.add_value('team_away', team_2_name)
        #         loader_total_team_away_under_opap2.add_value('team_away_under_350', price)
        #     elif label == "Over 3.75":
        #         loader_total_team_away_over_opap2.add_value('team_away', team_2_name)
        #         loader_total_team_away_over_opap2.add_value('team_away_over_375', price)
        #     elif label == "Under 3.75":
        #         loader_total_team_away_under_opap2.add_value('team_away', team_2_name)
        #         loader_total_team_away_under_opap2.add_value('team_away_under_375', price)
        #     elif label == "Over 4":
        #         loader_total_team_away_over_opap2.add_value('team_away', team_2_name)
        #         loader_total_team_away_over_opap2.add_value('team_away_over_400', price)
        #     elif label == "Under 4":
        #         loader_total_team_away_under_opap2.add_value('team_away', team_2_name)
        #         loader_total_team_away_under_opap2.add_value('team_away_under_400', price)
        #     elif label == "Over 4.25":
        #         loader_total_team_away_over_opap2.add_value('team_away', team_2_name)
        #         loader_total_team_away_over_opap2.add_value('team_away_over_425', price)
        #     elif label == "Under 4.25":
        #         loader_total_team_away_under_opap2.add_value('team_away', team_2_name)
        #         loader_total_team_away_under_opap2.add_value('team_away_under_425', price)
        #     elif label == "Over 4.5":
        #         loader_total_team_away_over_opap2.add_value('team_away', team_2_name)
        #         loader_total_team_away_over_opap2.add_value('team_away_over_450', price)
        #     elif label == "Under 4.5":
        #         loader_total_team_away_under_opap2.add_value('team_away', team_2_name)
        #         loader_total_team_away_under_opap2.add_value('team_away_under_450', price)
        #     elif label == "Over 4.75":
        #         loader_total_team_away_over_opap2.add_value('team_away', team_2_name)
        #         loader_total_team_away_over_opap2.add_value('team_away_over_475', price)
        #     elif label == "Under 4.75":
        #         loader_total_team_away_under_opap2.add_value('team_away', team_2_name)
        #         loader_total_team_away_under_opap2.add_value('team_away_under_475', price)
        #     elif label == "Over 5":
        #         loader_total_team_away_over_opap2.add_value('team_away', team_2_name)
        #         loader_total_team_away_over_opap2.add_value('team_away_over_500', price)
        #     elif label == "Under 5":
        #         loader_total_team_away_under_opap2.add_value('team_away', team_2_name)
        #         loader_total_team_away_under_opap2.add_value('team_away_under_500', price)
        #     elif label == "Over 5.5":
        #         loader_total_team_away_over_opap2.add_value('team_away', team_2_name)
        #         loader_total_team_away_over_opap2.add_value('team_away_over_550', price)
        #     elif label == "Under 5.5":
        #         loader_total_team_away_under_opap2.add_value('team_away', team_2_name)
        #         loader_total_team_away_under_opap2.add_value('team_away_under_550', price)
        #     total_team_away_over_live_data = loader_total_team_away_over_opap2.load_item()
        #     total_team_away_under_live_data = loader_total_team_away_under_opap2.load_item()
        #     team_away_over_no_live_opap.update(total_team_away_over_live_data)
        #     team_away_under_no_live_opap.update(total_team_away_under_live_data)
        # # yield calculator.team_away_bet_over_arb_finder_opap(position, team_away_over_no_live_opap)
        # # yield calculator.team_away_bet_under_arb_finder_opap(position, team_away_under_no_live_opap)
        # dictionary_team_away_over_opap[position] = dict(team_away_over_no_live_opap)
        # dictionary_team_away_under_opap[position] = dict(team_away_under_no_live_opap)
        # # yield write_to_json(r"temp_json_files\opap_json_temps\dictionary_team_away_over_opap.json", dictionary_team_away_over_opap)

        # # yield write_to_json(r"temp_json_files\opap_json_temps\dictionary_team_away_under_opap.json", dictionary_team_away_under_opap)

        # yield team_away_over_no_live_opap
        # yield team_away_under_no_live_opap
        #
        # # ΤΟ FOR LOOP ΤΟΥ 3 WAY HANDICAP..
        # handicap_3way_no_live_opap = loader_handicap_3way_opap.load_item()
        # handicap_3way_no_live_opap.update(no_live_data_opap)
        #
        # all_3_way_handicaps = resp_btn.xpath('//div[@class="AggregatedMarket ta-MarketType-4"]/div/div[2]/div/div/div/div/div/parent::div/parent::'
        #                                      'div/parent::div/parent::div/parent::div/preceding-sibling::div/div/following-sibling::div')
        # # handicap_3_way..
        # for handicap_odd in all_3_way_handicaps:
        #     time.sleep(1)
        #     loader_handicap_3way_opap2 = ItemLoader(item=Handicap3WayOpap(), selector=handicap_odd, response=response)
        #     time.sleep(1)
        #     handicap_label = handicap_odd.xpath('.//text()').get()
        #     loader_handicap_3way_opap2.add_value('handicap_3way_label', handicap_label)
        #
        #     loader_handicap_3way_opap2.add_xpath('handicap_3way_team_1', './/parent::div/parent::div/parent::div/div/div[2]/div/div/div/div/div/div/'
        #                                                                  'div/div/text()')
        #
        #     loader_handicap_3way_opap2.add_xpath('handicap_3way_team_1_price', './/parent::div/parent::div/parent::div/div/div[2]/div/div/div/div/'
        #                                                                        'div/div/div[3]/div/div/text()')
        #
        #     loader_handicap_3way_opap2.add_xpath('handicap_3way_draw', './/following::div[@style="visibility: visible; opacity: 1; flex-direction: '
        #                                                                'column; display: flex; flex: 1 1 auto; padding: 0px 2px; background-color: '
        #                                                                'rgb(0, 2, 16); overflow: hidden; transition-duration: 0.2s; '
        #                                                                'transition-property: visibility, height, opacity, transform; pointer-events: '
        #                                                                'initial;"]/div/div/div[2]/div/div/div/div/div/text()')
        #     loader_handicap_3way_opap2.add_xpath('handicap_3way_draw_price', './/following::div[@style="visibility: visible; opacity: 1; '
        #                                                                      'flex-direction: column; display: flex; flex: 1 1 auto; padding: '
        #                                                                      '0px 2px; background-color: rgb(0, 2, 16); overflow: hidden; '
        #                                                                      'transition-duration: 0.2s; transition-property: visibility, height, '
        #                                                                      'opacity, transform; pointer-events: initial;"]/div/div/'
        #                                                                      'div[2]/div/div/div/div[3]/div/div/text()')
        #     loader_handicap_3way_opap2.add_xpath('handicap_3way_team_2', './/following::div[@style="visibility: visible; opacity: 1; flex-direction: '
        #                                                                  'column; display: flex; flex: 1 1 auto; padding: 0px 2px; background-color:'
        #                                                                  ' rgb(0, 2, 16); overflow: hidden; transition-duration: 0.2s; '
        #                                                                  'transition-property: visibility, height, opacity, transform; '
        #                                                                  'pointer-events: initial;"]/div/div/div[3]/div/div/div/div/div/text()')
        #     loader_handicap_3way_opap2.add_xpath('handicap_3way_team_2_price', './/following::div[@style="visibility: visible; opacity: 1; '
        #                                                                        'flex-direction: column; display: flex; flex: 1 1 auto; padding: '
        #                                                                        '0px 2px; background-color: rgb(0, 2, 16); overflow: hidden; '
        #                                                                        'transition-duration: 0.2s; transition-property: visibility, height, '
        #                                                                        'opacity, transform; pointer-events: initial;"]/div/div/div[3]/'
        #                                                                        'div/div/div/div[3]/div/div/text()')
        #
        #     handicap1_live_data_item = loader_handicap_3way_opap2.load_item()
        #     handicap_3way_no_live_opap.update(handicap1_live_data_item)
        #     # yield calculator.handicap_3_way_dictionary_opap(position, handicap_3way_no_live_opap)
        #     dictionary_3_way_handicap_opap[position] = dict(handicap_3way_no_live_opap)
        #     # yield write_to_json(r"temp_json_files\opap_json_temps\dictionary_3_way_handicap_opap.json", dictionary_3_way_handicap_opap)

        #     yield handicap_3way_no_live_opap

        # To FOR LOOP TOY Money Line
        money_line_no_live_data_opap = loader_money_line_opap.load_item()
        money_line_no_live_data_opap.update(no_live_data_opap)
        all_moneyline_odds = resp_btn.xpath('//div[@class="AggregatedMarket ta-MarketType-1"]/div/div[2]/div/div/div/div/div')
        for moneyline_odd in all_moneyline_odds:
            loader_money_line_opap2 = ItemLoader(item=MoneyLineOpap(), selector=moneyline_odd, response=response)
            team = moneyline_odd.xpath('.//div/div/div/text()').get()
            price = moneyline_odd.xpath('.//div/following-sibling::div/div/div/text()').get()
            if team == team_1_name:
                loader_money_line_opap2.add_value('handicap_3way_label', f"Handicap {0}:{0}")
                loader_money_line_opap2.add_value('team_home_odd', price)
            elif team == team_2_name:
                loader_money_line_opap2.add_value('handicap_3way_label', f"Handicap {0}:{0}")
                loader_money_line_opap2.add_value('team_away_odd', price)
            elif team == "Draw":
                loader_money_line_opap2.add_value('handicap_3way_label', f"Handicap {0}:{0}")
                loader_money_line_opap2.add_value('draw_odd', price)
            money_line_live_data = loader_money_line_opap2.load_item()
            money_line_no_live_data_opap.update(money_line_live_data)
        # yield calculator.moneyline_3_way_dictionary_opap(position, money_line_no_live_data_opap)
        dictionary_money_line_opap[position] = dict(money_line_no_live_data_opap)
        # yield write_to_json(r"temp_json_files\opap_json_temps\dictionary_money_line_opap.json", dictionary_money_line_opap)
        yield write_to_json(r"data/dictionary_money_line_opap.json", dictionary_money_line_opap)
        yield money_line_no_live_data_opap

        # To Double Chance..
        double_chance_no_live_data_opap = loader_double_change.load_item()
        double_chance_no_live_data_opap.update(no_live_data_opap)
        all_double_changes = resp_btn.xpath('//div[contains(text(), "Double Chance")]/parent::div/following-sibling::div/div/div/div/div/div')
        indicator = 1
        for double_chance in all_double_changes:
            loader_double_change_opap_2 = ItemLoader(item=DoubleChangeOpap(), selector=double_chance, response=response)
            if double_chance.xpath('.//div/div/div/text()').get():
                if indicator == 1:
                    loader_double_change_opap_2.add_xpath("Double_Change_1X", './/div/div/div/div/text()')
                elif indicator == 3:
                    loader_double_change_opap_2.add_xpath("Double_Change_X2", './/div/div/div/div/text()')
                elif indicator == 2:
                    loader_double_change_opap_2.add_xpath("Double_Change_12", './/div/div/div/div/text()')
            indicator = indicator + 1
            double_chance_live_data = loader_double_change_opap_2.load_item()
            double_chance_no_live_data_opap.update(double_chance_live_data)
        # yield calculator.double_chance_opap(position=position, dictionary_double_chance=double_chance_no_live_data_opap)
        dictionary_double_chance_opap[position] = dict(double_chance_no_live_data_opap)
        # yield write_to_json(r"temp_json_files\opap_json_temps\dictionary_double_chance_opap.json", dictionary_double_chance_opap)
        yield write_to_json(r"data/dictionary_double_chance_opap.json", dictionary_double_chance_opap)
        yield double_chance_no_live_data_opap

        # Asian Handicap:
        handicap_2way_no_live_opap_team_home = loader_handicap_2way_opap_team_home.load_item()
        handicap_2way_no_live_opap_team_home.update(no_live_data_opap)
        handicap_2way_no_live_opap_team_away = loader_handicap_2way_opap_team_away.load_item()
        handicap_2way_no_live_opap_team_away.update(no_live_data_opap)

        if resp_btn.xpath('//div[contains(text(), "Asian Handicap")]/parent::div/following-sibling::div/div/div/div/div/div'):
            all_2_way_handicaps = resp_btn.xpath('//div[contains(text(), "Asian Handicap")]/parent::div/following-sibling::div/div/div/div/div/div')
            handicap_position = 0
            for handicap in all_2_way_handicaps:
                loader_handicap_2way_opap2_home_team = ItemLoader(item=Handicap2WayOpapHomeTeam(), selector=handicap, response=response)
                loader_handicap_2way_opap2_away_team = ItemLoader(item=Handicap2WayOpapAwayTeam(), selector=handicap, response=response)
                time.sleep(1)
                handicap_position += 1  # (in order to see if it is 1st o 2ond teams handicap)
                # team = handicap.xpath('.//div/div/div/text()').get()
                team_and_handicap_label = handicap.xpath('.//div/div/div/text()').get()
                try:
                    if team_1_name in team_and_handicap_label:
                        handicap_label = handicap.xpath('.//div/div[1]/div[3]/text()').get() # Type of Handicap -1, +1
                        if handicap_label is None:
                            handicap_label = 0
                            # Εναλλακτικά
                            # handicap_label = float(team_and_handicap_label[-1])
                        handicap_price = handicap.xpath('.//div[1]/div[3]/div/div/text()').get() # odd

                        loader_handicap_2way_opap2_home_team.add_value('handicap_2way_team_1', handicap_label)
                        loader_handicap_2way_opap2_home_team.add_value('handicap_2way_team_1_price', handicap_price)
                        loader_handicap_2way_opap2_home_team.add_value('handicap_2way_team_2_price', 1)
                        loader_handicap_2way_opap2_home_team.add_value('handicap_2way_label', f"Handicap {handicap_label}:0")
                        handicap_2_way_live_data_item_team_home = loader_handicap_2way_opap2_home_team.load_item()
                        handicap_2way_no_live_opap_team_home.update(handicap_2_way_live_data_item_team_home)
                        # yield calculator.handicap_2_way_dictionary_pinnacle(position, handicap_2way_no_live_opap_team_home)
                        dictionary_2_way_handicap_home_team_opap[position] = dict(handicap_2way_no_live_opap_team_home)
                        # yield write_to_json(r"temp_json_files\opap_json_temps\dictionary_2_way_handicap_home_team_opap.json",
                        #                     dictionary_2_way_handicap_home_team_opap)
                        yield write_to_json(r"data/dictionary_2_way_handicap_home_team_opap.json",
                                            dictionary_2_way_handicap_home_team_opap)
                        yield handicap_2way_no_live_opap_team_home

                    elif team_2_name in team_and_handicap_label:
                        handicap_label = handicap.xpath('.//div/div[1]/div[3]/text()').get()  # Type of Handicap -1, +1
                        if handicap_label is None:
                            handicap_label = 0
                            # Εναλλακτικά ή float ή int.
                            # handicap_label = float(team_and_handicap_label[-1])
                        handicap_price = handicap.xpath('.//div[1]/div[3]/div/div/text()').get()  # odd

                        loader_handicap_2way_opap2_away_team.add_value('handicap_2way_team_2', handicap_label)
                        loader_handicap_2way_opap2_away_team.add_value('handicap_2way_team_1_price', 1)
                        loader_handicap_2way_opap2_away_team.add_value('handicap_2way_team_2_price', handicap_price)
                        loader_handicap_2way_opap2_away_team.add_value('handicap_2way_label', f"Handicap 0:{handicap_label}")
                        handicap_2_way_live_data_item_team_away = loader_handicap_2way_opap2_away_team.load_item()
                        handicap_2way_no_live_opap_team_away.update(handicap_2_way_live_data_item_team_away)
                        # yield calculator.handicap_2_way_dictionary_pinnacle(position, handicap_2way_no_live_opap_team_away)
                        dictionary_2_way_handicap_away_team_opap[position] = dict(handicap_2way_no_live_opap_team_away)
                        # yield write_to_json(r"temp_json_files\opap_json_temps\dictionary_2_way_handicap_away_team_opap.json",
                        #                     dictionary_2_way_handicap_away_team_opap)
                        yield write_to_json(r"data/dictionary_2_way_handicap_away_team_opap.json",
                                            dictionary_2_way_handicap_away_team_opap)
                        yield handicap_2way_no_live_opap_team_away
                except:pass

        # Το Loop των Both_teams_to_score_Yes_Or_No.
        loader_both_teams_to_score_no_live_opap = loader_both_teams_to_score.load_item()
        loader_both_teams_to_score_no_live_opap.update(no_live_data_opap)

        if resp_btn.xpath('(//div[contains(text(), "Both Teams To Score")])[1]'):
            both_teams_to_score = resp_btn.xpath('((//div[contains(text(), "Both Teams To Score")])[1]/following::div/div/div[@style="display: '
                                                 'flex; padding: 6px 2px;"])[1]/div/div/div')
            for both_teams_to_score_yes_or_no in both_teams_to_score:
                loader_both_teams_to_score_2 = ItemLoader(item=BothTeamsToScoreOpap(), selector=both_teams_to_score_yes_or_no, response=response)
                yes_or_no = both_teams_to_score_yes_or_no.xpath('.//div/div/div/text()').get()
                price = both_teams_to_score_yes_or_no.xpath('.//div/div/div/div/text()').get()
                if yes_or_no == "Yes":
                    loader_both_teams_to_score_2.add_value("both_teams_to_score_yes", f'{yes_or_no}: {price}')
                elif yes_or_no == "No":
                    loader_both_teams_to_score_2.add_value("both_teams_to_score_no", f'{yes_or_no}: {price}')
                # loader_both_teams_to_score_2.add_value("price", price)
                both_teams_to_score_label_and_price = loader_both_teams_to_score_2.load_item()
                loader_both_teams_to_score_no_live_opap.update(both_teams_to_score_label_and_price)
            # yield calculator.both_teams_to_score_opap(position, loader_both_teams_to_score_no_live_opap)
            dictionary_both_teams_to_score_opap[position] = dict(loader_both_teams_to_score_no_live_opap)
            # yield write_to_json(r"temp_json_files\opap_json_temps\dictionary_both_teams_to_score_opap.json",
            #                     dictionary_both_teams_to_score_opap)
            yield write_to_json(r"data/dictionary_both_teams_to_score_opap.json",
                                dictionary_both_teams_to_score_opap)
            yield loader_both_teams_to_score_no_live_opap

        # Το Rest_Of_The_Match
        loader_rest_of_the_match_no_live_opap = loader_rest_of_the_match_opap.load_item()
        loader_rest_of_the_match_no_live_opap.update(no_live_data_opap)
        loader_rest_of_the_match_opap_2 = ItemLoader(item=RestOfTheMatch(), selector=resp_btn, response=response)
        team_1_rest_of_the_match = resp_btn.xpath(
            '//div[contains(text(), "To Win The Rest Of The Match")]/following::div[1]/div/div/div[1]/div/div/div/div[3]/div/div/text()').get()
        draw_rest_of_the_match = resp_btn.xpath('//div[contains(text(), "To Win The Rest Of The Match")]/following:'
                                                ':div[1]/div/div/div[2]/div/div/div/div[3]/div/div/text()').get()
        team_2_rest_of_the_match = resp_btn.xpath(
            '//div[contains(text(), "To Win The Rest Of The Match")]/following:'
            ':div[1]/div/div/div[3]/div/div/div/div[3]/div/div/text()').get()
        loader_rest_of_the_match_opap_2.add_value("team_home_odd", team_1_rest_of_the_match)
        loader_rest_of_the_match_opap_2.add_value("draw_odd", draw_rest_of_the_match)
        loader_rest_of_the_match_opap_2.add_value("team_away_odd", team_2_rest_of_the_match)
        loader_rest_of_the_match_opap_2.add_value('handicap_3way_label', f"Handicap {0}:{0}")
        rest_of_the_match_live = loader_rest_of_the_match_opap_2.load_item()
        loader_rest_of_the_match_no_live_opap.update(rest_of_the_match_live)
        dictionary_rest_of_the_match_opap[position] = dict(loader_rest_of_the_match_no_live_opap)
        yield write_to_json(r"data/dictionary_rest_of_the_match_opap.json",
                            dictionary_rest_of_the_match_opap)
        yield loader_rest_of_the_match_no_live_opap

        # Βελτίωσε το Rest of The Match.. Κάντα να μοιάζουν με το Money Line. DONE !
        # Κανε το ίδιο για Pinnacle..
        # φτιάξε το Arb Finder function rest of the match
