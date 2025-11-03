import scrapy
from scrapy.crawler import CrawlerProcess
from scrapy.signals import spider_closed
from scrapy import signals
import pandas as pd
import time
import random
import logging

class QuotesSpider(scrapy.Spider):
    name = "getNaverNews"
    datas = []  # 데이터를 저장할 리스트

    def start_requests(self):
        url_df = pd.read_excel("naver_url_data\sub1_20240801_20240831.xlsx")['url']  # URL이 저장된 Excel 파일 읽기
        custom_header = {
            "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36 Edg/128.0.0.0"
        }

        for i in url_df:
            url = i
            time.sleep(random.randint(1, 3) / 10)  # 타임 인터벌로 block 회피
            yield scrapy.Request(url=url, headers=custom_header, callback=self.parse)

    def parse(self, response):
        try:
            title = response.css("h2 > span::text").get()
            date = response.css('span.media_end_head_info_datestamp_time._ARTICLE_DATE_TIME::text').get()
            content_list = response.css('article::text').getall()
            content = " ".join(content_list).strip()  # 리스트를 문자열로 변환
            if response.css('em.media_end_head_journalist_name::text').get() == True :
                author = response.css('em.media_end_head_journalist_name::text').get().replace("기자","")
            else : 
                author = response.css('span.byline_s::text').get()[0:3]
            publisher = response.css('img[title]::attr(title)').get()
            update_date = response.css('span.media_end_head_info_datestamp_time._ARTICLE_MODIFY_DATE_TIME::text').get()
            url = response.url

            self.datas.append({
                'platform' : '네이버',
                'category' : '금융',
                'title': title,
                'content': content,
                'author': author,
                'publisher' : publisher,
                'publication_date': date,
                'update_date': update_date,
                'article_url': url
            })
        except Exception as e:
            logging.error(f"Error occurred: {e}")

    @classmethod
    def from_crawler(cls, crawler, *args, **kwargs):
        spider = super(QuotesSpider, cls).from_crawler(crawler, *args, **kwargs)
        crawler.signals.connect(spider.spider_closed, signal=signals.spider_closed)
        return spider

    def spider_closed(self, spider):
        # 스파이더 종료 시 데이터 저장
        df = pd.DataFrame(self.datas)
        df.to_excel("20240801_20240831_t.xlsx", index=False)  # 데이터를 excel 파일로 저장
        print("크롤링 완료, 파일 저장")

# 프로세스 설정 및 실행
process = CrawlerProcess()
process.crawl(QuotesSpider)
process.start()  # 크롤러 실행