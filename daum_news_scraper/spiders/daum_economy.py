# import scrapy


# # class DaumEconomySpider(scrapy.Spider):
# #     name = "daum_economy"
# #     allowed_domains = ["news.daum.net"]
# #     start_urls = ["http://news.daum.net/"]

# #     def parse(self, response):
# #         pass

# import scrapy
# from datetime import date, timedelta


# class DaumEconomySpider(scrapy.Spider):
#     name = "daum_economy"
    
#     # 기본 설정
#     base_url = "https://news.daum.net/breakingnews/economic/"
#     category_list = [
#         'finance', 'industry', 'employ', 'autos', 'stock',
#         'estate', 'consumer', 'worldeconomy', 'coin', 'pension',
#         'policy', 'startup',
#     ]
    
#     start_date = date(2023, 8, 1)
#     end_date = start_date + timedelta(days=1)
    
#     # 크롤링 시작 URL 설정
#     def start_requests(self):
#         current_date = self.start_date
#         while current_date <= self.end_date:
#             regDate = current_date.strftime("%Y%m%d")
#             for category in self.category_list:
#                 category_url = f"{self.base_url}{category}?regDate={regDate}&page=1"
#                 yield scrapy.Request(
#                     url=category_url,
#                     callback=self.parse_category,
#                     meta={'category': category, 'regDate': regDate, 'page': 1}
#                 )
#             current_date += timedelta(days=1)
    
#     # 각 카테고리 페이지 크롤링
#     def parse_category(self, response):
#         category = response.meta['category']
#         regDate = response.meta['regDate']
#         page = response.meta['page']
        
#         news_list = response.xpath("//ul[@class='list_news2']//li")
#         if not news_list:
#             self.log(f"No more news articles for category {category} on page {page}.")
#             return

#         for news in news_list:
#             title_link = news.xpath(".//a[@class='link_txt']/@href").get()
#             media = news.xpath(".//span[@class='info_news']/text()").get(default='').split('·')[0].strip()
            
#             if title_link:
#                 yield {
#                     'Category': category,
#                     'Date': regDate,
#                     'Url': title_link,
#                     'Media': media,
#                 }
        
#         # 다음 페이지로 이동
#         next_page = page + 1
#         next_page_url = f"{self.base_url}{category}?regDate={regDate}&page={next_page}"
#         yield scrapy.Request(
#             url=next_page_url,
#             callback=self.parse_category,
#             meta={'category': category, 'regDate': regDate, 'page': next_page}
#         )


import scrapy
from datetime import date, timedelta
from dateutil.relativedelta import relativedelta


class DaumEconomySpider(scrapy.Spider):
    name = "daum_economy"
    
    # 기본 설정
    base_url = "https://news.daum.net/breakingnews/economic/"
    category_list = [
        'finance', 'industry', 'employ', 'autos', 'stock',
        'estate', 'consumer', 'worldeconomy', 'coin', 'pension',
        'policy', 'startup',
    ]
    
    start_date = date(2023, 8, 1)
    end_date = start_date + relativedelta(months=1)
    
    # 중복 URL 체크를 위한 집합
    url_set = set()

    # 데이터 저장 리스트
    collected_data = []

    # 크롤링 시작 URL 설정
    def start_requests(self):
        """Scrapy의 요청 시작점. 처음에는 start_date를 기준으로 요청 시작"""
        current_date = self.start_date
        while current_date <= self.end_date:
            regDate = current_date.strftime("%Y%m%d")
            for category in self.category_list:
                category_url = f"{self.base_url}{category}?regDate={regDate}&page=1"
                yield scrapy.Request(
                    url=category_url,
                    callback=self.parse_category,
                    meta={'category': category, 'regDate': regDate, 'page': 1, 'current_date': current_date}
                )
            current_date += timedelta(days=1)

    # 각 카테고리 페이지 크롤링
    def parse_category(self, response):
        category = response.meta['category']
        regDate = response.meta['regDate']
        page = response.meta['page']
        
        # 뉴스 리스트를 담고 있는 부분을 찾습니다.
        news_list = response.xpath("//ul[contains(@class, 'list_news2')]//li")
        
        # 만약 뉴스가 없으면 페이지 끝에 도달한 것으로 판단하고 중단
        if not news_list:
            self.log(f"No more news articles for category {category} on page {page}.")
            return

        # 뉴스 데이터를 추출
        for news in news_list:
            title_link = news.xpath(".//a[@class='link_txt']/@href").get()
            media = news.xpath(".//span[@class='info_news']/text()").get(default='').split('·')[0].strip()
            
            if title_link and title_link not in self.url_set:
                self.url_set.add(title_link)  # 중복된 URL 방지
                self.collected_data.append({
                    'Category': category,
                    'Date': regDate,
                    'Url': title_link,
                    'Media': media,
                })
            else:
                self.log(f"Duplicate URL found: {title_link}. Stopping the crawl for this category.")
                return  # 중복된 URL이면 크롤링 종료

        # 페이지가 끝나지 않았으면 다음 페이지로 이동
        next_page = page + 1
        next_page_url = f"{self.base_url}{category}?regDate={regDate}&page={next_page}"
        
        self.log(f"Moving to next page {next_page} for category {category}")
        yield scrapy.Request(
            url=next_page_url,
            callback=self.parse_category,
            meta={'category': category, 'regDate': regDate, 'page': next_page}
        )

    def closed(self, reason):
        """크롤링이 끝나면 데이터를 저장"""
        import pandas as pd
        directory = './dataset'
        csv_filename = f'{directory}/daum_results_{self.start_date.strftime("%Y%m%d")}_to_{self.end_date.strftime("%Y%m%d")}.csv'
        
        df = pd.DataFrame(self.collected_data)
        df.to_csv(csv_filename, index=False, encoding='utf-8-sig')
        self.log(f"Data saved to {csv_filename}")
