import scrapy
from scrapy.crawler import CrawlerProcess
from scrapy.signals import spider_closed
import pandas as pd
import time
import random

class DaumSpider(scrapy.Spider):
    name = "getDaumNews" # 스크레피 이름
    datas=[]
    def start_requests(self):
        url_df=pd.read_csv("./daum_results_20240902.csv") # 저장된 url csv 파일 가져오기
        custom_header = {
            "user-agent":"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.4.1 Safari/605.1.15"
        }
        count = 0
        for i in url_df["Url"]: 
            url = i
            time.sleep(random.randint(1,3)/10) 
            print("Get Request No",count)
            count += 1
            yield scrapy.Request(url=url,headers=custom_header, callback=self.parse) 
    
    def parse(self,response):
        try:
            date=response.css('span.num_date::text').get()
            url=response.url
            title=response.css("h3.tit_view::text").get()
            article_text = response.css('div.article_view *::text').extract()
            full_text = ' '.join(article_text).strip()
            mod_date = "" # 다음은 수정날짜가 없음
            author=response.css("span.txt_info::text").get()
            #다음은 댓글이 없음
            self.datas.append({'Title':title,'Content':full_text,'Author':author,'Date':date,'Mod_Date':mod_date ,'Url': url}) 
        except:
            print("got error")

    def return_df_csv(self): # 데이터 프레임으로 저장
        df = pd.DataFrame(self.datas, columns=['Title','Content','Author','Date','Mod_Date' ,'Url'] )
        df.to_csv('./daum_results_20240902_data.csv')


    @classmethod # 클래스화
    def from_crawler(cls, crawler, *args, **kwargs):
        spider = super(DaumSpider, cls).from_crawler(crawler, *args, **kwargs)
        crawler.signals.connect(spider.return_df_csv, signal=spider_closed)
        return spider


# 실행 코드

process = CrawlerProcess()
process.crawl(DaumSpider)
process.start() # python 실행시 프로세스 실행