# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting



# useful for handling different item types with a single interface
# from itemadapter import ItemAdapter
# import logging
# import pymongo
# import sqlite3


class BetSpiderPipeline():
    # collection_name = "both_teams_to_score"
    #
    # def open_spider(self, spider):
    #     # logging.warning("SPIDER OPENED FROM PIPELINE")
    #     self.client = pymongo.MongoClient("url")
    #     self.db = self.client["both_teams_to_score"]
    #
    # def close_spider(self, spider):
    #     # logging.warning("SPIDER CLOSED FROM PIPELINE")
    #     self.client.close()

    def process_item(self, item, spider):
        # self.db[self.collection_name].insert(item)
        return item


# class SQLlitePipeline(object):
#     # collection_name = "both_teams_to_score"
#
#     def open_spider(self, spider):

#         # sqlite3.connect(":memory:", check_same_thread=False)
#         self.c = self.connection.cursor()
#         try:
#             self.c.execute('''
#                 CREATE TABLE both_teams_to_score(
#                     Match_Link TEXT,
#                     team_1 TEXT,
#                     team_2 TEXT,
#                     Date TEXT,
#                     field TEXT,
#                     league_name TEXT,
#                     both_teams_to_score_yes TEXT,
#                     both_teams_to_score_no TEXT
#                     )
#                ''')
#             self.connection.commit()
#         except sqlite3.OperationalError:
#             pass
#
#     def close_spider(self, spider):
#         self.connection.close()
#
#     def process_item(self, item, spider):
#         self.c.execute('''
#         INSERT INTO both_teams_to_score (Match_Link,team_1,team_2,Date,field,league_name,both_teams_to_score_yes,both_teams_to_score_no) VALUES(?,?,
#          ?,?,?,?,?,?)
#
#         ''', (
#             item.get('Match_Link'),
#             item.get('team_1'),
#             item.get('team_2'),
#             item.get('Date'),
#             item.get('field'),
#             item.get('league_name'),
#             item.get('both_teams_to_score_yes'),
#             item.get('both_teams_to_score_no')
#         ))
#         self.connection.commit()
#         return item

    # ΠΩΣ ΝΑ ΚΑΘΑΡΙΣΕΙ ΤΟ SQLDB..
    # ΠΩΣ ΝΑ ΑΠΟΘΗΚΕΥΣΕΣ ΣΕ ΣΙΓΚΕΚΡΙΜΕΝΟ ΦΑΚΕΛΟ ΤΟ SQL..
