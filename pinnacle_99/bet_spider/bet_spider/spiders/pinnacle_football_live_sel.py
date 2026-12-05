import scrapy
from scrapy_selenium import SeleniumRequest
import time
from scrapy import Selector
from ..pinnacle_football_live_items import DoubleChangePinnacle, TotalTeamAwayUnderPinnacle, TotalTeamHomeOverPinnacle, \
    TotalMatchBetOversPinnacle, MoneyLinePinnacle, TotalMatchBetUnderPinnacle, TotalTeamHomeUnderPinnacle, TotalTeamAwayOverPinnacle, \
    Handicap3WayPinnacle, NoLiveDataPinnacle, Handicap2WayPinnacleHomeTeam, Handicap2WayPinnacleAwayTeam, BothTeamsToScorePinnacle, RestOfTheMatch
from selenium.common.exceptions import NoSuchElementException
from scrapy.loader import ItemLoader
import json
from scrapy.exceptions import CloseSpider
from selenium.common.exceptions import InvalidSessionIdException
from ..beep import beep
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

dictionary_bet_over_pinnacle = {}
dictionary_bet_under_pinnacle = {}

dictionary_team_home_over_pinnacle = {}
dictionary_team_home_under_pinnacle = {}

dictionary_team_away_over_pinnacle = {}
dictionary_team_away_under_pinnacle = {}

dictionary_3_way_handicap_pinnacle = {}
dictionary_double_chance_pinnacle = {}
dictionary_money_line_pinnacle = {}

dictionary_2_way_handicap_home_team_pinnacle = {}
dictionary_2_way_handicap_away_team_pinnacle = {}
dictionary_both_teams_to_score_pinnacle = {}

dictionary_rest_of_the_match_pinnacle = {}


def write_to_json(filename, data_dictionary):
    with open(filename, 'w') as f:
        f.write(json.dumps(data_dictionary))

    # f = open(filename, 'w')
    # f.close()


print_number_pinnacle = []


# class MySpider(scrapy.Spider):
#     custom_settings = {'CONCURRENT_REQUESTS', 1}


class PinnacleFootballLiveSelSpider(scrapy.Spider):

    name = 'pinnacle_football_live_sel'
    allowed_domains = ['pinnacle.bet']

    @classmethod
    def from_crawler(cls, crawler, *args, **kwargs):
        raise RuntimeError("Live collection is disabled in this portfolio archive.")

    def parse_football_live_site(self, response):
        # time.sleep(8)
        driver = response.meta['driver']
        # Περιμένει τα Live Matches.
        while True:
            try:
                WebDriverWait(driver, 8).until(EC.presence_of_element_located((By.XPATH, '//div/a[contains(text(), "+")]')))
                break
            except TimeoutError:
                driver.reload()

        driver.set_window_size(1920, 5080)
        resp = Selector(text=driver.page_source)

        try:
            if not resp.xpath('//div[@id="username"]'):
                position = 99  # ΑΥΤΗ Η ΜΕΤΑΒΛΗΤΗ ΚΑΘΟΤΙΖΕΙ ΤΗ ΘΕΣΗ ΤΗΣ ΚΑΡΤΕΛΑΣ ΜΕΣΑ ΣΤΟ DICTIONARY.
                live_events_links_list = []
                events_links = resp.xpath('//a[contains(text(), "+")]/@href').getall()
                live_events_links_list.append(events_links[0])
                live_events_links_list.append(events_links[1])

                for link in events_links:
                    try:
                        live_events_links_list.append(link)
                    except:pass

                n = 0
                for event in live_events_links_list:
                    position = position + 1
                    time.sleep(2)
                    match_link = f"https://www.pinnacle.bet{live_events_links_list[n]}"
                    n += 1
                    yield SeleniumRequest(url=match_link, callback=self.parse_inside_match, wait_time=80, meta={"position": position},
                                          dont_filter=True # Πολύ σημαντικό αυτό. Σε συνδιασμό με τις λίστες των Links, λίνει το πρόβλημα των ελλειπών elements.
                                          # (των 2 πρώτων.)
                                          )
            elif resp.xpath('//div[@id="username"]'):
                beep()
                driver.quit()
                try:
                    CloseSpider('Loged Out')
                except InvalidSessionIdException:
                    CloseSpider('Loged Out')
        except:
            driver.quit()
            CloseSpider('Loged Out')

    def parse_inside_match(self, response):
        driver = response.meta['driver']
        # time.sleep(8)
        while True:
            try:
                WebDriverWait(driver, 8).until(EC.presence_of_element_located((By.XPATH, '//button[contains(text(), "All")]')))
                time.sleep(1)
                break
            except TimeoutError:
                driver.reload()
        driver.set_window_size(1920, 5080)
        time.sleep(1)
        resp = Selector(text=driver.page_source)
        if resp.xpath('//div[@id="username"]'):
            beep()
            driver.quit()
            raise CloseSpider()
        try:
            if not resp.xpath('//div[@id="username"]'):
                position = response.meta["position"]
                url_source = driver.current_url

                # Με Αυτά τα 2 For Loops Ανοίγουμε τις καρτέλες του αγώνα που μας ενδιαφέρουν
                # With This For We open the match site odds, with clicks on them
                try:
                    if driver.find_element_by_xpath('//button[contains(text(), "See all markets")]'):
                        button_all_markets = driver.find_element_by_xpath('//button[contains(text(), "See all markets")]')
                        driver.execute_script("arguments[0].click();", button_all_markets)
                    elif driver.find_element_by_xpath('//button[contains(text(), "see all markets")]'):
                        button_all_markets = driver.find_element_by_xpath('//button[contains(text(), "see all markets")]')
                        driver.execute_script("arguments[0].click();", button_all_markets)
                    time.sleep(1)
                except NoSuchElementException:
                    print("Button << All Markets >> did not found")

                # Έχει προστεθεί και το Button του <<See more>>.
                try:
                    buttons_see_more = driver.find_elements_by_xpath('//span[contains(text(), "See more")]')
                    for button_see_more in buttons_see_more:
                        driver.execute_script("arguments[0].click();", button_see_more)
                        time.sleep(1)
                except NoSuchElementException:
                    print("Button << See more >> did not found")

                # time.sleep(2)
                driver = response.meta['driver']
                driver.set_window_size(1920, 1080)
                resp_btn = Selector(text=driver.page_source)
                time.sleep(1)
                loader_money_line_pinnacle = ItemLoader(item=MoneyLinePinnacle(), selector=resp_btn, response=response)
                loader_double_change = ItemLoader(item=DoubleChangePinnacle(), selector=resp_btn, response=response)
                loader_total_team_home_over = ItemLoader(item=TotalTeamHomeOverPinnacle(), selector=resp_btn, response=response)
                loader_total_team_home_under = ItemLoader(item=TotalTeamHomeUnderPinnacle(), selector=resp_btn, response=response)
                loader_total_team_away_over = ItemLoader(item=TotalTeamAwayOverPinnacle(), selector=resp_btn, response=response)
                loader_total_team_away_under = ItemLoader(item=TotalTeamAwayUnderPinnacle(), selector=resp_btn, response=response)
                loader_betover_pinnacle = ItemLoader(item=TotalMatchBetOversPinnacle(), selector=resp_btn, response=response)
                loader_betunder_pinnacle = ItemLoader(item=TotalMatchBetUnderPinnacle(), selector=resp_btn, response=response)
                loader_handicap_3way_pinnacle = ItemLoader(item=Handicap3WayPinnacle(), selector=resp_btn, response=response)
                loader_handicap_2way_pinnacle_team_home = ItemLoader(item=Handicap2WayPinnacleHomeTeam(), selector=resp_btn, response=response)
                loader_handicap_2way_pinnacle_team_away = ItemLoader(item=Handicap2WayPinnacleAwayTeam(), selector=resp_btn, response=response)
                loader_no_live_data = ItemLoader(item=NoLiveDataPinnacle(), selector=resp_btn, response=response)
                loader_both_teams_to_score = ItemLoader(item=BothTeamsToScorePinnacle(), selector=resp_btn, response=response)
                loader_rest_of_the_match_pinnacle = ItemLoader(item=RestOfTheMatch(), selector=resp_btn, response=response)

                try:
                    team_1_name = resp_btn.xpath('(//div/label/text())[1]').get().replace('\u200b', '')
                    loader_no_live_data.add_value("team_1", team_1_name)
                    team_2_name = resp_btn.xpath('(//div/label/text())[2]').get().replace('\u200b', '')
                    loader_no_live_data.add_value("team_2", team_2_name)
                except:
                    print("Cant Fint Teams Names")
                league_name_1 = resp_btn.xpath('//li[@data-test-id="Breadcrumb-Item-League"]/a/text()').get()
                league_name_2 = resp_btn.xpath('//li/span/text()').get()
                try:
                    if "vs." not in league_name_2:
                        league_name = league_name_1 + " " + league_name_2
                        loader_no_live_data.add_value("league_name", league_name)
                    elif "vs." in league_name_2:
                        league_name = league_name_1
                        loader_no_live_data.add_value("league_name", league_name)
                except TypeError:
                    print("League Doesnt Exist.")

                loader_no_live_data.add_value("Match_Link", url_source)

                # ΕΔΩ ΦΟΡΤΩΝΕΙΣ ΤΗΝ ΤΑΜΠΕΛΑ ΤΟΥ ΚΑΘΕ LOADER
                loader_betover_pinnacle.add_value("field", 'TOTAL BET OVER PINNACLE')
                loader_money_line_pinnacle.add_value("field", 'MONEY LINE PINNACLE')
                loader_betunder_pinnacle.add_value("field", 'TOTAL BET UNDER PINNACLE')
                loader_total_team_home_over.add_value("field", 'TOTAL HOME TEAM OVER PINNACLE')
                loader_total_team_away_over.add_value("field", 'TOTAL AWAY TEAM OVER PINNACLE')
                loader_total_team_away_under.add_value("field", 'TOTAL AWAY TEAM UNDER PINNACLE')
                loader_double_change.add_value("field", 'DOUBLE CHANCE PINNACLE')
                loader_total_team_home_under.add_value("field", 'TOTAL HOME TEAM UNDER PINNACLE')
                loader_handicap_3way_pinnacle.add_value("field", '3 WAY HANDICAP PINNACLE')
                loader_handicap_2way_pinnacle_team_home.add_value("field", '2 WAY HANDICAP PINNACLE')
                loader_handicap_2way_pinnacle_team_away.add_value("field", '2 WAY HANDICAP PINNACLE')
                loader_both_teams_to_score.add_value("field", 'BOTH TEAMS TO SCORE PINNACLE')
                loader_rest_of_the_match_pinnacle.add_value("field", 'TO WIN THE REST OF THE MATCH PINNACLE')

                # ΕΔΩ ΦΟΡΤΩΝΕΙΣ τον NO LIVE LOADER
                no_live_data_pinnacle = loader_no_live_data.load_item()

                # Παίρνει ΟΛΑ τα Live UNDER OVER του Αγώνα. Δουλεύει Τέλεια.
                # ΤΟ FOR LOOP Των BETOVER-UNDER
                # bet_over_no_live_pinnacle = loader_betover_pinnacle.load_item()
                # bet_under_no_live_pinnacle = loader_betunder_pinnacle.load_item()
                # bet_over_no_live_pinnacle.update(no_live_data_pinnacle)
                # bet_under_no_live_pinnacle.update(no_live_data_pinnacle)
                #
                # all_betovers_betunders_pinnacle = resp_btn.xpath('(//span[contains(text(), "Total – Main")]/following::div[1])[1]/div/div/div/a')
                #
                # for item in all_betovers_betunders_pinnacle:
                #     time.sleep(1)
                #     loader_betover2_pinnacle = ItemLoader(item=TotalMatchBetOversPinnacle(), selector=item, response=response)
                #     loader_betunder2_pinnacle = ItemLoader(item=TotalMatchBetUnderPinnacle(), selector=item, response=response)
                #     bet_label = item.xpath('.//span[1]/text()').get()
                #     price = item.xpath('.//span[2]/text()').get()
                #     if bet_label == "Over 0.25":
                #         loader_betover2_pinnacle.add_value("Total_Over_25", price)
                #     elif bet_label == "Under 0.25":
                #         loader_betunder2_pinnacle.add_value("Total_Under_25", price)
                #     elif bet_label == "Over 0.5":
                #         loader_betover2_pinnacle.add_value("Total_Over_50", price)
                #     elif bet_label == "Under 0.5":
                #         loader_betunder2_pinnacle.add_value("Total_Under_50", price)
                #     elif bet_label == "Over 0.75":
                #         loader_betover2_pinnacle.add_value("Total_Over_75", price)
                #     elif bet_label == "Under 0.75":
                #         loader_betunder2_pinnacle.add_value("Total_Under_75", price)
                #     elif bet_label == "Over 1":
                #         loader_betover2_pinnacle.add_value("Total_Over_100", price)
                #     elif bet_label == "Under 1":
                #         loader_betunder2_pinnacle.add_value("Total_Under_100", price)
                #     elif bet_label == "Over 1.25":
                #         loader_betover2_pinnacle.add_value("Total_Over_125", price)
                #     elif bet_label == "Under 1.25":
                #         loader_betunder2_pinnacle.add_value("Total_Under_125", price)
                #     elif bet_label == "Over 1.5":
                #         loader_betover2_pinnacle.add_value("Total_Over_150", price)
                #     elif bet_label == "Under 1.5":
                #         loader_betunder2_pinnacle.add_value("Total_Under_150", price)
                #     elif bet_label == "Over 1.75":
                #         loader_betover2_pinnacle.add_value("Total_Over_175", price)
                #     elif bet_label == "Under 1.75":
                #         loader_betunder2_pinnacle.add_value("Total_Under_175", price)
                #     elif bet_label == "Over 2":
                #         loader_betover2_pinnacle.add_value("Total_Over_200", price)
                #     elif bet_label == "Under 2":
                #         loader_betunder2_pinnacle.add_value("Total_Under_200", price)
                #     elif bet_label == "Over 2.25":
                #         loader_betover2_pinnacle.add_value("Total_Over_225", price)
                #     elif bet_label == "Under 2.25":
                #         loader_betunder2_pinnacle.add_value("Total_Under_225", price)
                #     elif bet_label == "Over 2.5":
                #         loader_betover2_pinnacle.add_value("Total_Over_250", price)
                #     elif bet_label == "Under 2.5":
                #         loader_betunder2_pinnacle.add_value("Total_Under_250", price)
                #     elif bet_label == "Over 2.75":
                #         loader_betover2_pinnacle.add_value("Total_Over_275", price)
                #     elif bet_label == "Under 2.75":
                #         loader_betunder2_pinnacle.add_value("Total_Under_275", price)
                #     elif bet_label == "Over 3":
                #         loader_betover2_pinnacle.add_value("Total_Over_300", price)
                #     elif bet_label == "Under 3":
                #         loader_betunder2_pinnacle.add_value("Total_Under_300", price)
                #     elif bet_label == "Over 3.25":
                #         loader_betover2_pinnacle.add_value("Total_Over_325", price)
                #     elif bet_label == "Under 3.25":
                #         loader_betunder2_pinnacle.add_value("Total_Under_325", price)
                #     elif bet_label == "Over 3.5":
                #         loader_betover2_pinnacle.add_value("Total_Over_350", price)
                #     elif bet_label == "Under 3.5":
                #         loader_betunder2_pinnacle.add_value("Total_Under_350", price)
                #     elif bet_label == "Over 3.75":
                #         loader_betover2_pinnacle.add_value("Total_Over_375", price)
                #     elif bet_label == "Under 3.75":
                #         loader_betunder2_pinnacle.add_value("Total_Under_375", price)
                #     elif bet_label == "Over 4":
                #         loader_betover2_pinnacle.add_value("Total_Over_400", price)
                #     elif bet_label == "Under 4":
                #         loader_betunder2_pinnacle.add_value("Total_Under_400", price)
                #     elif bet_label == "Over 4.25":
                #         loader_betover2_pinnacle.add_value("Total_Over_425", price)
                #     elif bet_label == "Under 4.25":
                #         loader_betunder2_pinnacle.add_value("Total_Under_425", price)
                #     elif bet_label == "Over 4.5":
                #         loader_betover2_pinnacle.add_value("Total_Over_450", price)
                #     elif bet_label == "Under 4.5":
                #         loader_betunder2_pinnacle.add_value("Total_Under_450", price)
                #     elif bet_label == "Over 4.75":
                #         loader_betover2_pinnacle.add_value("Total_Over_475", price)
                #     elif bet_label == "Under 4.75":
                #         loader_betunder2_pinnacle.add_value("Total_Under_475", price)
                #     elif bet_label == "Over 5":
                #         loader_betover2_pinnacle.add_value("Total_Over_500", price)
                #     elif bet_label == "Under 5":
                #         loader_betunder2_pinnacle.add_value("Total_Under_500", price)
                #     elif bet_label == "Over 5.25":
                #         loader_betover2_pinnacle.add_value("Total_Over_525", price)
                #     elif bet_label == "Under 5.25":
                #         loader_betunder2_pinnacle.add_value("Total_Under_525", price)
                #     elif bet_label == "Over 5.5":
                #         loader_betover2_pinnacle.add_value("Total_Over_550", price)
                #     elif bet_label == "Under 5.5":
                #         loader_betunder2_pinnacle.add_value("Total_Under_550", price)
                #     elif bet_label == "Over 5.75":
                #         loader_betover2_pinnacle.add_value("Total_Over_575", price)
                #     elif bet_label == "Under 5.75":
                #         loader_betunder2_pinnacle.add_value("Total_Under_575", price)
                #     elif bet_label == "Over 6":
                #         loader_betover2_pinnacle.add_value("Total_Over_600", price)
                #     elif bet_label == "Under 6":
                #         loader_betunder2_pinnacle.add_value("Total_Under_600", price)
                #     elif bet_label == "Over 6.5":
                #         loader_betover2_pinnacle.add_value("Total_Over_650", price)
                #     elif bet_label == "Under 6.5":
                #         loader_betunder2_pinnacle.add_value("Total_Under_650", price)
                #     elif bet_label == "Over 7.5":
                #         loader_betover2_pinnacle.add_value("Total_Over_750", price)
                #     elif bet_label == "Under 7.5":
                #         loader_betunder2_pinnacle.add_value("Total_Under_750", price)
                #     loader_betover_live_data = loader_betover2_pinnacle.load_item()
                #     loader_betunder_live_data = loader_betunder2_pinnacle.load_item()
                #     bet_over_no_live_pinnacle.update(loader_betover_live_data)
                #     bet_under_no_live_pinnacle.update(loader_betunder_live_data)
                # # yield calculator.bet_over_arb_finder_pinnacle(position, bet_over_no_live_pinnacle)
                # # yield calculator.bet_under_arb_finder_pinnacle(position, bet_under_no_live_pinnacle)
                # dictionary_bet_over_pinnacle[position] = dict(bet_over_no_live_pinnacle)
                # dictionary_bet_under_pinnacle[position] = dict(bet_under_no_live_pinnacle)
                # # yield write_to_json(r"temp_json_files\pinnacle_json_temps\dictionary_bet_over_pinnacle.json", dictionary_bet_over_pinnacle)


                # # yield bet_over_no_live_pinnacle
                # # yield bet_under_no_live_pinnacle

                # # Οι Αποδίσεις των Ομάδων Για Τα δύο FOR LOOPS που Ακολουθούν....ΔΟΥΛΕΥΟΥΝ ΤΕΛΕΙΑ ΚΑΙ ΤΑ ΔΥΟ.
                # team_home_over_no_live_pinnacle = loader_total_team_home_over.load_item()
                # team_home_under_no_live_pinnacle = loader_total_team_home_under.load_item()
                # team_home_over_no_live_pinnacle.update(no_live_data_pinnacle)
                # team_home_under_no_live_pinnacle.update(no_live_data_pinnacle)
                #
                # # Οι Αποδόσεις UNDER OVER της Home ΟΜΑΔΑΣ
                #
                # team_total_home_match_odds = resp_btn.xpath('//div[@class="style_title__2Y8r7 collapse-title"]/span[contains(text(), "Team Total – Main")]/'
                #                                             'parent::div/following-sibling::div/div/a')
                # p = 0
                # for team_total_home_match_odd in team_total_home_match_odds:
                #     time.sleep(0.3)
                #     p = p + 1
                #     loader_total_team_home_over2 = ItemLoader(item=TotalTeamHomeOverPinnacle(), selector=team_total_home_match_odd, response=response)
                #     loader_total_team_home_under2 = ItemLoader(item=TotalTeamHomeUnderPinnacle(), selector=team_total_home_match_odd, response=response)
                #     label = team_total_home_match_odd.xpath('.//span[@class="label"]/text()').get()
                #     price = team_total_home_match_odd.xpath('.//span[@class="price"]/text()').get()
                #
                #     if p < 3:
                #
                #         if label == "Over 0.25":
                #             loader_total_team_home_over2.add_xpath('team_home', './/parent::div/parent::div/ul/li[1]/text()')
                #             loader_total_team_home_over2.add_value('team_home_over_25', price)
                #         elif label == "Under 0.25":
                #             loader_total_team_home_under2.add_xpath('team_home', './/parent::div/parent::div/ul/li[1]/text()')
                #             loader_total_team_home_under2.add_value('team_home_under_25', price)
                #         elif label == "Over 0.5":
                #             loader_total_team_home_over2.add_xpath('team_home', './/parent::div/parent::div/ul/li[1]/text()')
                #             loader_total_team_home_over2.add_value('team_home_over_50', price)
                #         elif label == "Under 0.5":
                #             loader_total_team_home_under2.add_xpath('team_home', './/parent::div/parent::div/ul/li[1]/text()')
                #             loader_total_team_home_under2.add_value('team_home_under_50', price)
                #         elif label == "Over 0.75":
                #             loader_total_team_home_over2.add_xpath('team_home', './/parent::div/parent::div/ul/li[1]/text()')
                #             loader_total_team_home_over2.add_value('team_home_over_75', price)
                #         elif label == "Under 0.75":
                #             loader_total_team_home_under2.add_xpath('team_home', './/parent::div/parent::div/ul/li[1]/text()')
                #             loader_total_team_home_under2.add_value('team_home_under_75', price)
                #         elif label == "Over 1":
                #             loader_total_team_home_over2.add_xpath('team_home', './/parent::div/parent::div/ul/li[1]/text()')
                #             loader_total_team_home_over2.add_value('team_home_over_100', price)
                #         elif label == "Under 1":
                #             loader_total_team_home_under2.add_xpath('team_home', './/parent::div/parent::div/ul/li[1]/text()')
                #             loader_total_team_home_under2.add_value('team_home_under_100', price)
                #         elif label == "Over 1.25":
                #             loader_total_team_home_over2.add_xpath('team_home', './/parent::div/parent::div/ul/li[1]/text()')
                #             loader_total_team_home_over2.add_value('team_home_over_125', price)
                #         elif label == "Under 1.25":
                #             loader_total_team_home_under2.add_xpath('team_home', './/parent::div/parent::div/ul/li[1]/text()')
                #             loader_total_team_home_under2.add_value('team_home_under_125', price)
                #         elif label == "Over 1.5":
                #             loader_total_team_home_over2.add_xpath('team_home', './/parent::div/parent::div/ul/li[1]/text()')
                #             loader_total_team_home_over2.add_value('team_home_over_150', price)
                #         elif label == "Under 1.5":
                #             loader_total_team_home_under2.add_xpath('team_home', './/parent::div/parent::div/ul/li[1]/text()')
                #             loader_total_team_home_under2.add_value('team_home_under_150', price)
                #         elif label == "Over 1.75":
                #             loader_total_team_home_over2.add_xpath('team_home', './/parent::div/parent::div/ul/li[1]/text()')
                #             loader_total_team_home_over2.add_value('team_home_over_175', price)
                #         elif label == "Under 1.75":
                #             loader_total_team_home_under2.add_xpath('team_home', './/parent::div/parent::div/ul/li[1]/text()')
                #             loader_total_team_home_under2.add_value('team_home_under_175', price)
                #         elif label == "Over 2":
                #             loader_total_team_home_over2.add_xpath('team_home', './/parent::div/parent::div/ul/li[1]/text()')
                #             loader_total_team_home_over2.add_value('team_home_over_200', price)
                #         elif label == "Under 2":
                #             loader_total_team_home_under2.add_xpath('team_home', './/parent::div/parent::div/ul/li[1]/text()')
                #             loader_total_team_home_under2.add_value('team_home_under_200', price)
                #         elif label == "Over 2.25":
                #             loader_total_team_home_over2.add_xpath('team_home', './/parent::div/parent::div/ul/li[1]/text()')
                #             loader_total_team_home_over2.add_value('team_home_over_225', price)
                #         elif label == "Under 2.25":
                #             loader_total_team_home_under2.add_xpath('team_home', './/parent::div/parent::div/ul/li[1]/text()')
                #             loader_total_team_home_under2.add_value('team_home_under_225', price)
                #         elif label == "Over 2.5":
                #             loader_total_team_home_over2.add_xpath('team_home', './/parent::div/parent::div/ul/li[1]/text()')
                #             loader_total_team_home_over2.add_value('team_home_over_250', price)
                #         elif label == "Under 2.5":
                #             loader_total_team_home_under2.add_xpath('team_home', './/parent::div/parent::div/ul/li[1]/text()')
                #             loader_total_team_home_under2.add_value('team_home_under_250', price)
                #         elif label == "Over 2.75":
                #             loader_total_team_home_over2.add_xpath('team_home', './/parent::div/parent::div/ul/li[1]/text()')
                #             loader_total_team_home_over2.add_value('team_home_over_275', price)
                #         elif label == "Under 2.75":
                #             loader_total_team_home_under2.add_xpath('team_home', './/parent::div/parent::div/ul/li[1]/text()')
                #             loader_total_team_home_under2.add_value('team_home_under_275', price)
                #         elif label == "Over 3":
                #             loader_total_team_home_over2.add_xpath('team_home', './/parent::div/parent::div/ul/li[1]/text()')
                #             loader_total_team_home_over2.add_value('team_home_over_300', price)
                #         elif label == "Under 3":
                #             loader_total_team_home_under2.add_xpath('team_home', './/parent::div/parent::div/ul/li[1]/text()')
                #             loader_total_team_home_under2.add_value('team_home_under_300', price)
                #         elif label == "Over 3.25":
                #             loader_total_team_home_over2.add_xpath('team_home', './/parent::div/parent::div/ul/li[1]/text()')
                #             loader_total_team_home_over2.add_value('team_home_over_325', price)
                #         elif label == "Under 3.25":
                #             loader_total_team_home_under2.add_xpath('team_home', './/parent::div/parent::div/ul/li[1]/text()')
                #             loader_total_team_home_under2.add_value('team_home_under_325', price)
                #         elif label == "Over 3.5":
                #             loader_total_team_home_over2.add_xpath('team_home', './/parent::div/parent::div/ul/li[1]/text()')
                #             loader_total_team_home_over2.add_value('team_home_over_350', price)
                #         elif label == "Under 3.5":
                #             loader_total_team_home_under2.add_xpath('team_home', './/parent::div/parent::div/ul/li[1]/text()')
                #             loader_total_team_home_under2.add_value('team_home_under_350', price)
                #         elif label == "Over 3.75":
                #             loader_total_team_home_over2.add_xpath('team_home', './/parent::div/parent::div/ul/li[1]/text()')
                #             loader_total_team_home_over2.add_value('team_home_over_375', price)
                #         elif label == "Under 3.75":
                #             loader_total_team_home_under2.add_xpath('team_home', './/parent::div/parent::div/ul/li[1]/text()')
                #             loader_total_team_home_under2.add_value('team_home_under_375', price)
                #         elif label == "Over 4":
                #             loader_total_team_home_over2.add_xpath('team_home', './/parent::div/parent::div/ul/li[1]/text()')
                #             loader_total_team_home_over2.add_value('team_home_over_400', price)
                #         elif label == "Under 4":
                #             loader_total_team_home_under2.add_xpath('team_home', './/parent::div/parent::div/ul/li[1]/text()')
                #             loader_total_team_home_under2.add_value('team_home_under_400', price)
                #         elif label == "Over 4.25":
                #             loader_total_team_home_over2.add_xpath('team_home', './/parent::div/parent::div/ul/li[1]/text()')
                #             loader_total_team_home_over2.add_value('team_home_over_425', price)
                #         elif label == "Under 4.25":
                #             loader_total_team_home_under2.add_xpath('team_home', './/parent::div/parent::div/ul/li[1]/text()')
                #             loader_total_team_home_under2.add_value('team_home_under_425', price)
                #         elif label == "Over 4.5":
                #             loader_total_team_home_over2.add_xpath('team_home', './/parent::div/parent::div/ul/li[1]/text()')
                #             loader_total_team_home_over2.add_value('team_home_over_450', price)
                #         elif label == "Under 4.5":
                #             loader_total_team_home_under2.add_xpath('team_home', './/parent::div/parent::div/ul/li[1]/text()')
                #             loader_total_team_home_under2.add_value('team_home_under_450', price)
                #         elif label == "Over 4.75":
                #             loader_total_team_home_over2.add_xpath('team_home', './/parent::div/parent::div/ul/li[1]/text()')
                #             loader_total_team_home_over2.add_value('team_home_over_475', price)
                #         elif label == "Under 4.75":
                #             loader_total_team_home_under2.add_xpath('team_home', './/parent::div/parent::div/ul/li[1]/text()')
                #             loader_total_team_home_under2.add_value('team_home_under_475', price)
                #         elif label == "Over 5":
                #             loader_total_team_home_over2.add_xpath('team_home', './/parent::div/parent::div/ul/li[1]/text()')
                #             loader_total_team_home_over2.add_value('team_home_over_500', price)
                #         elif label == "Under 5":
                #             loader_total_team_home_under2.add_xpath('team_home', './/parent::div/parent::div/ul/li[1]/text()')
                #             loader_total_team_home_under2.add_value('team_home_under_500', price)
                #         elif label == "Over 5.5":
                #             loader_total_team_home_over2.add_xpath('team_home', './/parent::div/parent::div/ul/li[1]/text()')
                #             loader_total_team_home_over2.add_value('team_home_over_550', price)
                #         elif label == "Under 5.5":
                #             loader_total_team_home_under2.add_xpath('team_home', './/parent::div/parent::div/ul/li[1]/text()')
                #             loader_total_team_home_under2.add_value('team_home_under_550', price)
                #     total_team_home_over_live_data = loader_total_team_home_over2.load_item()
                #     total_team_home_under_live_data = loader_total_team_home_under2.load_item()
                #     team_home_over_no_live_pinnacle.update(total_team_home_over_live_data)
                #     team_home_under_no_live_pinnacle.update(total_team_home_under_live_data)
                # # yield calculator.team_home_bet_over_arb_finder_pinnacle(position, team_home_over_no_live_pinnacle)
                # # yield calculator.team_home_bet_under_arb_finder_pinnacle(position, team_home_under_no_live_pinnacle)
                # dictionary_team_home_over_pinnacle[position] = dict(team_home_over_no_live_pinnacle)
                # dictionary_team_home_under_pinnacle[position] = dict(team_home_under_no_live_pinnacle)


                # # yield team_home_over_no_live_pinnacle
                # # yield team_home_under_no_live_pinnacle
                #
                # # Με Αυτό Το Loop Συνεχίζουμε με τα Under Over Της Away ΟΜΑΔΑΣ.
                # team_away_over_no_live_pinnacle = loader_total_team_away_over.load_item()
                # team_away_under_no_live_pinnacle = loader_total_team_away_under.load_item()
                # team_away_over_no_live_pinnacle.update(no_live_data_pinnacle)
                # team_away_under_no_live_pinnacle.update(no_live_data_pinnacle)
                #
                # team_total_away_match_odds = resp_btn.xpath('//div[@class="style_title__2Y8r7 collapse-title"]/span[contains(text(), "Team Total – Main")]/'
                #                                             'parent::div/following-sibling::div/div/a')
                # y = 0
                # for team_total_away_match_odd in team_total_away_match_odds:
                #     time.sleep(0.3)
                #     y = y + 1
                #     loader_total_team_away_over2 = ItemLoader(item=TotalTeamAwayOverPinnacle(), selector=team_total_away_match_odd, response=response)
                #     loader_total_team_away_under2 = ItemLoader(item=TotalTeamAwayUnderPinnacle(), selector=team_total_away_match_odd, response=response)
                #     label = team_total_away_match_odd.xpath('.//span[1]/text()').get()
                #     price = team_total_away_match_odd.xpath('.//span[2]/text()').get()
                #     if 2 < y < 5:
                #         if label == "Over 0.25":
                #             loader_total_team_away_over2.add_xpath('team_away', './/parent::div/parent::div/ul/li[2]/text()')
                #             loader_total_team_away_over2.add_value('team_away_over_25', price)
                #         elif label == "Under 0.25":
                #             loader_total_team_away_under2.add_xpath('team_away', './/parent::div/parent::div/ul/li[2]/text()')
                #             loader_total_team_away_under2.add_value('team_away_under_25', price)
                #         elif label == "Over 0.5":
                #             loader_total_team_away_over2.add_xpath('team_away', './/parent::div/parent::div/ul/li[2]/text()')
                #             loader_total_team_away_over2.add_value('team_away_over_50', price)
                #         elif label == "Under 0.5":
                #             loader_total_team_away_under2.add_xpath('team_away', './/parent::div/parent::div/ul/li[2]/text()')
                #             loader_total_team_away_under2.add_value('team_away_under_50', price)
                #         elif label == "Over 0.75":
                #             loader_total_team_away_over2.add_xpath('team_away', './/parent::div/parent::div/ul/li[2]/text()')
                #             loader_total_team_away_over2.add_value('team_away_over_75', price)
                #         elif label == "Under 0.75":
                #             loader_total_team_away_under2.add_xpath('team_away', './/parent::div/parent::div/ul/li[2]/text()')
                #             loader_total_team_away_under2.add_value('team_away_under_75', price)
                #         elif label == "Over 1":
                #             loader_total_team_away_over2.add_xpath('team_away', './/parent::div/parent::div/ul/li[2]/text()')
                #             loader_total_team_away_over2.add_value('team_away_over_100', price)
                #         elif label == "Under 1":
                #             loader_total_team_away_under2.add_xpath('team_away', './/parent::div/parent::div/ul/li[2]/text()')
                #             loader_total_team_away_under2.add_value('team_away_under_100', price)
                #         elif label == "Over 1.25":
                #             loader_total_team_away_over2.add_xpath('team_away', './/parent::div/parent::div/ul/li[2]/text()')
                #             loader_total_team_away_over2.add_value('team_away_over_125', price)
                #         elif label == "Under 1.25":
                #             loader_total_team_away_under2.add_xpath('team_away', './/parent::div/parent::div/ul/li[2]/text()')
                #             loader_total_team_away_under2.add_value('team_away_under_125', price)
                #         elif label == "Over 1.5":
                #             loader_total_team_away_over2.add_xpath('team_away', './/parent::div/parent::div/ul/li[2]/text()')
                #             loader_total_team_away_over2.add_value('team_away_over_150', price)
                #         elif label == "Under 1.5":
                #             loader_total_team_away_under2.add_xpath('team_away', './/parent::div/parent::div/ul/li[2]/text()')
                #             loader_total_team_away_under2.add_value('team_away_under_150', price)
                #         elif label == "Over 1.75":
                #             loader_total_team_away_over2.add_xpath('team_away', './/parent::div/parent::div/ul/li[2]/text()')
                #             loader_total_team_away_over2.add_value('team_away_over_175', price)
                #         elif label == "Under 1.75":
                #             loader_total_team_away_under2.add_xpath('team_away', './/parent::div/parent::div/ul/li[2]/text()')
                #             loader_total_team_away_under2.add_value('team_away_under_175', price)
                #         elif label == "Over 2":
                #             loader_total_team_away_over2.add_xpath('team_away', './/parent::div/parent::div/ul/li[2]/text()')
                #             loader_total_team_away_over2.add_value('team_away_over_200', price)
                #         elif label == "Under 2":
                #             loader_total_team_away_under2.add_xpath('team_away', './/parent::div/parent::div/ul/li[2]/text()')
                #             loader_total_team_away_under2.add_value('team_away_under_200', price)
                #         elif label == "Over 2.25":
                #             loader_total_team_away_over2.add_xpath('team_away', './/parent::div/parent::div/ul/li[2]/text()')
                #             loader_total_team_away_over2.add_value('team_away_over_225', price)
                #         elif label == "Under 2.25":
                #             loader_total_team_away_under2.add_xpath('team_away', './/parent::div/parent::div/ul/li[2]/text()')
                #             loader_total_team_away_under2.add_value('team_away_under_225', price)
                #         elif label == "Over 2.5":
                #             loader_total_team_away_over2.add_xpath('team_away', './/parent::div/parent::div/ul/li[2]/text()')
                #             loader_total_team_away_over2.add_value('team_away_over_250', price)
                #         elif label == "Under 2.5":
                #             loader_total_team_away_under2.add_xpath('team_away', './/parent::div/parent::div/ul/li[2]/text()')
                #             loader_total_team_away_under2.add_value('team_away_under_250', price)
                #         elif label == "Over 2.75":
                #             loader_total_team_away_over2.add_xpath('team_away', './/parent::div/parent::div/ul/li[2]/text()')
                #             loader_total_team_away_over2.add_value('team_away_over_275', price)
                #         elif label == "Under 2.75":
                #             loader_total_team_away_under2.add_xpath('team_away', './/parent::div/parent::div/ul/li[2]/text()')
                #             loader_total_team_away_under2.add_value('team_away_under_275', price)
                #         elif label == "Over 3":
                #             loader_total_team_away_over2.add_xpath('team_away', './/parent::div/parent::div/ul/li[2]/text()')
                #             loader_total_team_away_over2.add_value('team_away_over_300', price)
                #         elif label == "Under 3":
                #             loader_total_team_away_under2.add_xpath('team_away', './/parent::div/parent::div/ul/li[2]/text()')
                #             loader_total_team_away_under2.add_value('team_away_under_300', price)
                #         elif label == "Over 3.25":
                #             loader_total_team_away_over2.add_xpath('team_away', './/parent::div/parent::div/ul/li[2]/text()')
                #             loader_total_team_away_over2.add_value('team_away_over_325', price)
                #         elif label == "Under 3.25":
                #             loader_total_team_away_under2.add_xpath('team_away', './/parent::div/parent::div/ul/li[2]/text()')
                #             loader_total_team_away_under2.add_value('team_away_under_325', price)
                #         elif label == "Over 3.5":
                #             loader_total_team_away_over2.add_xpath('team_away', './/parent::div/parent::div/ul/li[2]/text()')
                #             loader_total_team_away_over2.add_value('team_away_over_350', price)
                #         elif label == "Under 3.5":
                #             loader_total_team_away_under2.add_xpath('team_away', './/parent::div/parent::div/ul/li[2]/text()')
                #             loader_total_team_away_under2.add_value('team_away_under_350', price)
                #         elif label == "Over 3.75":
                #             loader_total_team_away_over2.add_xpath('team_away', './/parent::div/parent::div/ul/li[2]/text()')
                #             loader_total_team_away_over2.add_value('team_away_over_375', price)
                #         elif label == "Under 3.75":
                #             loader_total_team_away_under2.add_xpath('team_away', './/parent::div/parent::div/ul/li[2]/text()')
                #             loader_total_team_away_under2.add_value('team_away_under_375', price)
                #         elif label == "Over 4":
                #             loader_total_team_away_over2.add_xpath('team_away', './/parent::div/parent::div/ul/li[2]/text()')
                #             loader_total_team_away_over2.add_value('team_away_over_400', price)
                #         elif label == "Under 4":
                #             loader_total_team_away_under2.add_xpath('team_away', './/parent::div/parent::div/ul/li[2]/text()')
                #             loader_total_team_away_under2.add_value('team_away_under_400', price)
                #         elif label == "Over 4.25":
                #             loader_total_team_away_over2.add_xpath('team_away', './/parent::div/parent::div/ul/li[2]/text()')
                #             loader_total_team_away_over2.add_value('team_away_over_425', price)
                #         elif label == "Under 425":
                #             loader_total_team_away_under2.add_xpath('team_away', './/parent::div/parent::div/ul/li[2]/text()')
                #             loader_total_team_away_under2.add_value('team_away_under_425', price)
                #         elif label == "Over 4.5":
                #             loader_total_team_away_over2.add_xpath('team_away', './/parent::div/parent::div/ul/li[2]/text()')
                #             loader_total_team_away_over2.add_value('team_away_over_450', price)
                #         elif label == "Under 4.5":
                #             loader_total_team_away_under2.add_xpath('team_away', './/parent::div/parent::div/ul/li[2]/text()')
                #             loader_total_team_away_under2.add_value('team_away_under_450', price)
                #         elif label == "Over 4.75":
                #             loader_total_team_away_over2.add_xpath('team_away', './/parent::div/parent::div/ul/li[2]/text()')
                #             loader_total_team_away_over2.add_value('team_away_over_475', price)
                #         elif label == "Under 4.75":
                #             loader_total_team_away_under2.add_xpath('team_away', './/parent::div/parent::div/ul/li[2]/text()')
                #             loader_total_team_away_under2.add_value('team_away_under_475', price)
                #         elif label == "Over 5":
                #             loader_total_team_away_over2.add_xpath('team_away', './/parent::div/parent::div/ul/li[2]/text()')
                #             loader_total_team_away_over2.add_value('team_away_over_500', price)
                #         elif label == "Under 5":
                #             loader_total_team_away_under2.add_xpath('team_away', './/parent::div/parent::div/ul/li[2]/text()')
                #             loader_total_team_away_under2.add_value('team_away_under_500', price)
                #         elif label == "Over 5.5":
                #             loader_total_team_away_over2.add_xpath('team_away', './/parent::div/parent::div/ul/li[2]/text()')
                #             loader_total_team_away_over2.add_value('team_away_over_550', price)
                #         elif label == "Under 5.5":
                #             loader_total_team_away_under2.add_xpath('team_away', './/parent::div/parent::div/ul/li[2]/text()')
                #             loader_total_team_away_under2.add_value('team_away_under_550', price)
                #     total_team_away_over_live_data = loader_total_team_away_over2.load_item()
                #     total_team_away_under_live_data = loader_total_team_away_under2.load_item()
                #     team_away_over_no_live_pinnacle.update(total_team_away_over_live_data)
                #     team_away_under_no_live_pinnacle.update(total_team_away_under_live_data)
                # # yield calculator.team_away_bet_over_arb_finder_pinnacle(position, team_away_over_no_live_pinnacle)
                # # yield calculator.team_away_bet_under_arb_finder_pinnacle(position, team_away_under_no_live_pinnacle)
                # dictionary_team_away_over_pinnacle[position] = dict(team_away_over_no_live_pinnacle)
                # dictionary_team_away_under_pinnacle[position] = dict(team_away_under_no_live_pinnacle)


                # # yield team_away_over_no_live_pinnacle
                # # yield team_away_under_no_live_pinnacle
                #
                # # ΤΟ FOR LOOP ΤΟΥ 3 WAY HANDICAP..
                # handicap_3way_no_live_pinnacle = loader_handicap_3way_pinnacle.load_item()
                # handicap_3way_no_live_pinnacle.update(no_live_data_pinnacle)
                # all_3_way_handicaps = resp_btn.xpath('//div[@data-collapsed="false"]/div/following::span[contains(text(), "3-way Handicap")]')
                #
                # for handicap_odd in all_3_way_handicaps:
                #     time.sleep(0.3)
                #     try:
                #         loader_handicap_3way_pinnacle2 = ItemLoader(item=Handicap3WayPinnacle(), selector=handicap_odd, response=response)
                #         time.sleep(1)
                #         converted_handicap_goals_number_for_team_1 = float(handicap_odd.xpath('.//parent::div/following::div[1]/div/a[1]/span[1]/text()').get()[-3:-1])
                #         converted_handicap_goals_number_for_team_2 = float(handicap_odd.xpath('.//parent::div/following::div[1]/div/a[3]/span[1]/text()').get()[-3:-1])
                #         converted_handicap = f"Handicap {converted_handicap_goals_number_for_team_1}:{converted_handicap_goals_number_for_team_2}"
                #         loader_handicap_3way_pinnacle2.add_value('handicap_3way_label', converted_handicap)
                #         # To <<.//>> και να μην υπάρχει δουλεύει..
                #         loader_handicap_3way_pinnacle2.add_xpath('handicap_3way_team_1', './/parent::div/parent::div/div[2]/div/a/span[1]/text()')
                #         loader_handicap_3way_pinnacle2.add_xpath('handicap_3way_team_1_price', './/parent::div/parent::div/div[2]/div/a/span[2]/text()')
                #         loader_handicap_3way_pinnacle2.add_xpath('handicap_3way_draw', './/parent::div/parent::div/div[2]/div/a[2]/span[1]/text()')
                #         loader_handicap_3way_pinnacle2.add_xpath('handicap_3way_draw_price', './/parent::div/parent::div/div[2]/div/a[2]/span[2]/text()')
                #         loader_handicap_3way_pinnacle2.add_xpath('handicap_3way_team_2', './/parent::div/parent::div/div[2]/div/a[3]/span[1]/text()')
                #         loader_handicap_3way_pinnacle2.add_xpath('handicap_3way_team_2_price', './/parent::div/parent::div/div[2]/div/a[3]/span[2]/text()')
                #         handicap1_live_data_item = loader_handicap_3way_pinnacle2.load_item()
                #         handicap_3way_no_live_pinnacle.update(handicap1_live_data_item)
                #         # yield calculator.handicap_3_way_dictionary_pinnacle(position, handicap_3way_no_live_pinnacle)
                #         dictionary_3_way_handicap_pinnacle[position] = dict(handicap_3way_no_live_pinnacle)

                #                             dictionary_3_way_handicap_pinnacle)
                #         # yield handicap_3way_no_live_pinnacle
                #     except TypeError:
                #         print("No 3_way_handicap")










                # Το παρακάτω For Loop για MoneyLine δουλεύει τέλεια.
                # Βαζουμε το INDI για να καταλαβαίνει πότε το team_home_loader είναι ενημερωμένο και πότε όχι.

                # Το Loop των Both_teams_to_score_Yes_Or_No.
                loader_both_teams_to_score_no_live_pinnacle = loader_both_teams_to_score.load_item()
                loader_both_teams_to_score_no_live_pinnacle.update(no_live_data_pinnacle)

                # Φτιάξε τα Paths Για Pinnacle. Μετά το Calculator και μετά το Function Στο Arb_Finder..
                # ΤΟ ΙΔΙΟ ΠΡΑΓΜΑ ΥΠΑΡΧΕΙ ΠΑΡΑΚΑΤΩ. ΓΙΑ ΛΟΓΟΥ΅ΑΞΙΟΠΙΣΤΩΝ DATA.
                try:
                    try:
                        both_teams_to_score = driver.find_element_by_xpath('//span[text()="Both Teams To Score"]/parent::div/parent::div[@data-collapsed="true"]')
                        driver.execute_script("arguments[0].click();", both_teams_to_score)
                    except:
                        pass
                    time.sleep(0.5)
                    both_teams_to_score = resp_btn.xpath('//span[text()="Both Teams To Score"]/following::span[1]/following::div[1]/div/div/button')
                    for both_teams_to_score_yes_or_no in both_teams_to_score:
                        loader_both_teams_to_score_2 = ItemLoader(item=BothTeamsToScorePinnacle(), selector=both_teams_to_score_yes_or_no, response=response)
                        yes_or_no = both_teams_to_score_yes_or_no.xpath('.//span[1]/text()').get()
                        price = both_teams_to_score_yes_or_no.xpath('.//span[2]/text()').get()
                        if yes_or_no == "Yes":
                            loader_both_teams_to_score_2.add_value("both_teams_to_score_yes", f'{yes_or_no}: {price}')
                        elif yes_or_no == "No":
                            loader_both_teams_to_score_2.add_value("both_teams_to_score_no", f'{yes_or_no}: {price}')
                        # loader_both_teams_to_score_2.add_value("price", price)
                        both_teams_to_score_label_and_price = loader_both_teams_to_score_2.load_item()
                        loader_both_teams_to_score_no_live_pinnacle.update(both_teams_to_score_label_and_price)
                    # yield calculator.both_teams_to_score_pinnacle(position, loader_both_teams_to_score_no_live_pinnacle)
                    dictionary_both_teams_to_score_pinnacle[position] = dict(loader_both_teams_to_score_no_live_pinnacle)
                    yield write_to_json(r"data/dictionary_both_teams_to_score_pinnacle.json",
                                        dictionary_both_teams_to_score_pinnacle)
                    yield loader_both_teams_to_score_no_live_pinnacle
                except:
                    pass

                money_line_no_live_data = loader_money_line_pinnacle.load_item()
                money_line_no_live_data.update(no_live_data_pinnacle)

                money_line_odds = resp_btn.xpath('//span[contains(text(), "Money Line – Game")]/following::div[1]/div/div/button')
                try:
                    indi = 0
                    for money_line_odd in money_line_odds:
                        time.sleep(0.5)
                        loader_money_line_pinnacle2 = ItemLoader(item=MoneyLinePinnacle(), selector=money_line_odd, response=response)
                        # label = money_line_odd.xpath('.//span[1]/text()').get()
                        odd = money_line_odd.xpath('.//span[2]/text()').get()
                        if indi == 0:
                            # loader_money_line_pinnacle2.add_value('label', label)
                            loader_money_line_pinnacle2.add_value('handicap_3way_label', f"Handicap {0}:{0}")
                            loader_money_line_pinnacle2.add_value('team_home_odd', odd)
                        elif indi == 1:
                            loader_money_line_pinnacle2.add_value('handicap_3way_label', f"Handicap {0}:{0}")
                            loader_money_line_pinnacle2.add_value('draw_odd', odd)
                        elif indi == 2:
                            loader_money_line_pinnacle2.add_value('handicap_3way_label', f"Handicap {0}:{0}")
                            loader_money_line_pinnacle2.add_value('team_away_odd', odd)
                        indi = indi + 1
                        money_line_live_data = loader_money_line_pinnacle2.load_item()
                        money_line_no_live_data.update(money_line_live_data)

                    # yield calculator.moneyline_3_way_dictionary_pinnacle(position, money_line_no_live_data)
                    dictionary_money_line_pinnacle[position] = dict(money_line_no_live_data)
                    yield write_to_json(r"data/dictionary_money_line_pinnacle.json", dictionary_money_line_pinnacle)
                    yield money_line_no_live_data
                except TypeError:
                    print("Problem With Draw")

                # Το παρακάτω For Loop για Double_chance.
                try:
                    all_double_chance_odds = resp_btn.xpath('//span[text()="Double Chance"]/parent::div/parent::div[@data-collapsed="false"]/'
                                                            'div[2]/div/div/button')
                    double_chance_no_live_data_pinnacle = loader_double_change.load_item()
                    double_chance_no_live_data_pinnacle.update(no_live_data_pinnacle)
                    for item in all_double_chance_odds:
                        time.sleep(1)
                        loader_double_change2 = ItemLoader(item=DoubleChangePinnacle(), selector=item, response=response)
                        label = item.xpath('.//span[1]/text()').get()
                        price = item.xpath('.//span[2]/text()').get()
                        if "or Draw" in label:
                            loader_double_change2.add_value('Double_Change_1X', price)
                        elif "Draw or" in label:
                            loader_double_change2.add_value('Double_Change_X2', price)
                        elif "or" in label:
                            loader_double_change2.add_value("Double_Change_12", price)
                        double_change_live_data = loader_double_change2.load_item()
                        double_chance_no_live_data_pinnacle.update(double_change_live_data)
                    # yield calculator.double_chance_pinnacle(position=position, dictionary_double_chance=double_chance_no_live_data_pinnacle)
                    dictionary_double_chance_pinnacle[position] = dict(double_chance_no_live_data_pinnacle)
                    yield write_to_json(r"data/dictionary_double_chance_pinnacle.json", dictionary_double_chance_pinnacle)
                    yield double_chance_no_live_data_pinnacle
                except:
                    print("Double Chance Not Found in This Match.")

                # Το Handicap_2_way.
                # Κοίτα το όταν έχει μόνο δύο τιμές, αν δουλεύον τα Paths. ΕΝΔΕΧΩΜΕΝΩΣ Να Βγάλει πρόβλημα.
                handicap_2way_no_live_pinnacle_team_home = loader_handicap_2way_pinnacle_team_home.load_item()
                handicap_2way_no_live_pinnacle_team_home.update(no_live_data_pinnacle)
                handicap_2way_no_live_pinnacle_team_away = loader_handicap_2way_pinnacle_team_away.load_item()
                handicap_2way_no_live_pinnacle_team_away.update(no_live_data_pinnacle)

                all_2_way_handicaps = resp_btn.xpath('(//span[text()="Handicap – Game"])[1]/following::div[1]/div/div/button')

                try:
                    handicap_position = 0
                    for handicap in all_2_way_handicaps:
                        loader_handicap_2way_pinnacle2_home_team = ItemLoader(item=Handicap2WayPinnacleHomeTeam(), selector=handicap, response=response)
                        loader_handicap_2way_pinnacle2_away_team = ItemLoader(item=Handicap2WayPinnacleAwayTeam(), selector=handicap, response=response)
                        time.sleep(0.5)
                        handicap_position += 1  # (in order to see if it is 1st o 2ond teams handicap)
                        handicap_label = handicap.xpath('.//span[1]/text()').get().replace(" ", "")
                        handicap_price = handicap.xpath('.//span[2]/text()').get()
                        if (handicap_position % 2) != 0:
                            loader_handicap_2way_pinnacle2_home_team.add_value('handicap_2way_team_1', handicap_label)
                            loader_handicap_2way_pinnacle2_home_team.add_value('handicap_2way_team_1_price', handicap_price)
                            loader_handicap_2way_pinnacle2_home_team.add_value('handicap_2way_team_2_price', 1)
                            loader_handicap_2way_pinnacle2_home_team.add_value('handicap_2way_label', f"Handicap {handicap_label}:0")
                            handicap_2_way_live_data_item_team_home = loader_handicap_2way_pinnacle2_home_team.load_item()
                            handicap_2way_no_live_pinnacle_team_home.update(handicap_2_way_live_data_item_team_home)
                            # yield calculator.handicap_2_way_dictionary_pinnacle(position, handicap_2way_no_live_pinnacle_team_home)
                            dictionary_2_way_handicap_home_team_pinnacle[position] = dict(handicap_2way_no_live_pinnacle_team_home)
                            yield write_to_json(r"data/dictionary_2_way_handicap_home_team_pinnacle.json",
                                                dictionary_2_way_handicap_home_team_pinnacle)
                            yield handicap_2way_no_live_pinnacle_team_home
                        elif (handicap_position % 2) == 0:
                            loader_handicap_2way_pinnacle2_away_team.add_value('handicap_2way_team_2', handicap_label)
                            loader_handicap_2way_pinnacle2_away_team.add_value('handicap_2way_team_1_price', 1)
                            loader_handicap_2way_pinnacle2_away_team.add_value('handicap_2way_team_2_price', handicap_price)
                            loader_handicap_2way_pinnacle2_away_team.add_value('handicap_2way_label', f"Handicap 0:{handicap_label}")
                            handicap_2_way_live_data_item_team_away = loader_handicap_2way_pinnacle2_away_team.load_item()
                            handicap_2way_no_live_pinnacle_team_away.update(handicap_2_way_live_data_item_team_away)
                            # yield calculator.handicap_2_way_dictionary_pinnacle(position, handicap_2way_no_live_pinnacle_team_away)
                            dictionary_2_way_handicap_away_team_pinnacle[position] = dict(handicap_2way_no_live_pinnacle_team_away)
                            yield write_to_json(r"data/dictionary_2_way_handicap_away_team_pinnacle.json",
                                                dictionary_2_way_handicap_away_team_pinnacle)
                            yield handicap_2way_no_live_pinnacle_team_away
                except AttributeError:
                    print("No Attribute for Handicap 2 way. Probably No Data for Handicap 2 Way.")
                except UnboundLocalError:
                    print("Probably No Data for Handicap 2 Way.")

                # Το Loop των Both_teams_to_score_Yes_Or_No. ΤΟ ΕΧΩ ΔΕΥΤΕΡΗ ΦΟΡΑ..
                loader_both_teams_to_score_no_live_pinnacle = loader_both_teams_to_score.load_item()
                loader_both_teams_to_score_no_live_pinnacle.update(no_live_data_pinnacle)

                # Φτιάξε τα Paths Για Pinnacle. Μετά το Calculator και μετά το Function Στο Arb_Finder..
                # if resp_btn.xpath('(//span[contains(text(), "Both Teams To Score")])[1]'):
                try:
                    try:
                        both_teams_to_score = driver.find_element_by_xpath('//span[text()="Both Teams To Score"]/parent::div/parent::div[@data-collapsed="true"]')
                        driver.execute_script("arguments[0].click();", both_teams_to_score)
                    except:
                        pass
                    time.sleep(0.5)
                    both_teams_to_score = resp_btn.xpath('//span[text()="Both Teams To Score"]/following::span[1]/following::div[1]/div/div/button')
                    for both_teams_to_score_yes_or_no in both_teams_to_score:
                        loader_both_teams_to_score_2 = ItemLoader(item=BothTeamsToScorePinnacle(), selector=both_teams_to_score_yes_or_no, response=response)
                        yes_or_no = both_teams_to_score_yes_or_no.xpath('.//span[1]/text()').get()
                        price = both_teams_to_score_yes_or_no.xpath('.//span[2]/text()').get()
                        if yes_or_no == "Yes":
                            loader_both_teams_to_score_2.add_value("both_teams_to_score_yes", f'{yes_or_no}: {price}')
                        elif yes_or_no == "No":
                            loader_both_teams_to_score_2.add_value("both_teams_to_score_no", f'{yes_or_no}: {price}')
                        # loader_both_teams_to_score_2.add_value("price", price)
                        both_teams_to_score_label_and_price = loader_both_teams_to_score_2.load_item()
                        loader_both_teams_to_score_no_live_pinnacle.update(both_teams_to_score_label_and_price)
                    # yield calculator.both_teams_to_score_pinnacle(position, loader_both_teams_to_score_no_live_pinnacle)
                    dictionary_both_teams_to_score_pinnacle[position] = dict(loader_both_teams_to_score_no_live_pinnacle)
                    yield write_to_json(r"data/dictionary_both_teams_to_score_pinnacle.json",
                                        dictionary_both_teams_to_score_pinnacle)
                    yield loader_both_teams_to_score_no_live_pinnacle
                except:pass

        except:
            # print("Should Close 2")
            beep()
            driver.quit()
            # sys.exit()
            raise CloseSpider('Loged Out')




















