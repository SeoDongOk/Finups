# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

# import scrapy


# class DaumNewsScraperItem(scrapy.Item):
#     # define the fields for your item here like:
#     # name = scrapy.Field()
#     pass


import scrapy


class NewsScraperItem(scrapy.Item):
    Category = scrapy.Field()
    Date = scrapy.Field()
    Url = scrapy.Field()
    Media = scrapy.Field()