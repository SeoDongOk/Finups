# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
# from itemadapter import ItemAdapter
# class DaumNewsScraperPipeline:
#     def process_item(self, item, spider):
#         return item


# # csv저장하는거 만들면됨
import csv
import os

class NewsScraperPipeline:

    def open_spider(self, spider):
        # 저장할 디렉토리 경로 설정
        directory = './dataset'

        # 디렉토리가 존재하지 않으면 생성
        if not os.path.exists(directory):
            os.makedirs(directory)

        # 파일 경로 설정
        file_path = f'{directory}/daum_news_{spider.start_date.strftime("%Y%m%d")}_to_{spider.end_date.strftime("%Y%m%d")}.csv'
        
        # CSV 파일 열기
        self.file = open(file_path, 'w', newline='', encoding='utf-8-sig')
        self.writer = csv.DictWriter(self.file, fieldnames=['Category', 'Date', 'Url', 'Media'])
        self.writer.writeheader()
        

    def close_spider(self, spider):
        self.file.close()
        

    def process_item(self, item, spider):
        self.writer.writerow(item)
        return item
