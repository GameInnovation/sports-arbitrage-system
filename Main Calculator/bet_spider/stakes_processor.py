# total_bet_stake = 0
# book_maker_odd_1 = float
# book_maker_odd_2 = float
#
#
# def input_bet_total_stake_by_user():
#     try:
#         stake = float(input("Enter Your Total Bet Stake Please: "))
#         global total_bet_stake
#         total_bet_stake = stake
#         print("Your Stake Is: ", total_bet_stake)
#         # get_bet_arbs_odds(2, 5)
#         return stake
#     except ValueError:
#         print("Only Numbers Please")
#         input_bet_total_stake_by_user()
#
#
# def get_bet_arbs_odds(book_maker_odd1, book_maker_odd2):
#     # Τα μετατρπέπει σε Float Αλλά δεν χρειάζεται.
#     # global book_maker_odd_1
#     # global book_maker_odd_2
#     # book_maker_odd_1 = book_maker_odd1
#     # book_maker_odd_2 = book_maker_odd2
#
#     if total_bet_stake > 0:
#         # print("Your Total Bet Stake Is:", total_bet_stake)
#         book_makers_stakes = stake_arbs_final_output(total_bet=total_bet_stake, book_maker_odd1=book_maker_odd1, book_maker_odd2=book_maker_odd2)
#         # print(float("{:.2f}".format(book_makers_stakes[0])), float("{:.2f}".format(book_makers_stakes[1])))
#
#         return book_makers_stakes
#     else:
#         user_gives_stake_here()
#
#
# def user_gives_stake_here():
#     global total_bet_stake
#     try:
#         print("+++++++++")
#         total_bet_stake = float(input("We Found An Arb. Enter Your Stake Please: "))
#         # total_bet_stake = total_bet
#         print("+++++++++")
#         # global total_bet_stake
#         bookmakers_stakes = list(stake_arbs_final_output(total_bet=total_bet_stake, book_maker_odd1=book_maker_odd_1, book_maker_odd2=book_maker_odd_2))
#         print(float("{:.2f}".format(bookmakers_stakes[0])), float("{:.2f}".format(bookmakers_stakes[1])))
#
#         return
#
#     except ValueError:
#         print("Bet Total Stake Is Needed, Only Numbers Please")
#         user_gives_stake_here()
#
#
# def stake_arbs_final_output(total_bet, book_maker_odd1, book_maker_odd2):
#     # Τα μετατρπέπει σε Float
#     # global book_maker_odd_1
#     # global book_maker_odd_2
#     # book_maker_odd_1 = book_maker_odd1
#     # book_maker_odd_2 = book_maker_odd2
#     if total_bet > 0 and book_maker_odd1 and book_maker_odd2:
#         combined_market_margin = ((1 / book_maker_odd1) * 100 + (1 / book_maker_odd2) * 100)
#         bookmakers_a_stake = (total_bet * ((1 / book_maker_odd1) * 100) / combined_market_margin)
#         bookmakers_b_stake = (total_bet * ((1 / book_maker_odd2) * 100) / combined_market_margin)
#         return bookmakers_a_stake, bookmakers_b_stake
#     else:
#         return (55, 100)