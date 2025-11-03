import scrapy
from scrapy.crawler import CrawlerProcess
from scrapy.signals import spider_closed
import pandas as pd
import time
import random


class QuotesSpider(scrapy.Spider):
    name = "getNaverNews" # 스크레피 이름
    datas=[] # 데이터 입력
    def start_requests(self):
        url_df=pd.read_csv("./sep_3_urls.csv") # 저장된 url csv 파일 가져오기
        custom_header = {
            "user-agent":"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.4.1 Safari/605.1.15"
        } # header 설정 (변경해야함)
        
        # reqeust.get(url)
        for i in url_df["url"]: 
            url = i
            time.sleep(random.randint(1,3)/10) # 타임 인터벌로 block 회피
            yield scrapy.Request(url=url,headers=custom_header, callback=self.parse) # 스크래핑 동작 시작, 
    
    def parse(self,response):
        try:
            # 읽어온 html에서 특정 태그의 데이터 가져오기
            # <span class= "media_end_head_info_datestamp_time" data-date-time={"~"}>
            # <h2 stlye={~~~}> 
            # attr(stlye)
            #<h2>
            #   <span>{~~~~~}</sapn>
            #</h2>
            date=response.css('span.media_end_head_info_datestamp_time::attr(data-date-time)').get() #span 태그, media_end_head_info_datestamp_time 클래스를 가진것. 그것의 요소 data-date-time 요소 가져오기
            url=response.url
            title=response.css("h2 > span::text").get() # h2 태그 하위 span 태그의 text
            article_text = response.css('article::text').getall()
            full_text = ' '.join(article_text).strip()
            self.datas.append({"date":date,"url":url,"title":title,"full_text":full_text}) 
        except:
            print("got error")

    def return_df_csv(self): # 데이터 프레임으로 저장
        df=pd.DataFrame(self.datas, columns=["date","url","title","full_text"])
        df.to_csv('./naver_news_urls_data2.csv')


    @classmethod # 클래스화
    def from_crawler(cls, crawler, *args, **kwargs):
        spider = super(QuotesSpider, cls).from_crawler(crawler, *args, **kwargs) # spider 설정
        crawler.signals.connect(spider.return_df_csv, signal=spider_closed) # 크롤링 완료 => datas에 데이터 모두 입력 완료, return_df_csv함수 실행
        return spider


# 실행 코드

process = CrawlerProcess()
process.crawl(QuotesSpider)
process.start() # python 실행시 프로세스 실행