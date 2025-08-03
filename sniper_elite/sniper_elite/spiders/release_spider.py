from pathlib import Path

import scrapy

from sniper_elite.settings import URLS
from sniper_elite.email import send_email

KEYWORDS = [
    "sniper elite 6",
    "rew release",
    "release date",
    "new mission",
    "season pass",
    "prepare"
]

class ReleaseSpider(scrapy.Spider):
    name = "releases"
    allowed_domains = ["sniperelite.com"]

    async def start(self):        
        for url in URLS:
            yield scrapy.Request(url=url, callback=self.parse)

    def parse(self, response): 
        dict_response = {}
        for release in response.css("div.latest-list_meta"):
            dict_response = {
                "title": release.css("h3.latest-list_title::text").get(),
                "date": release.css("span.latest-list_date::text").get(),
                "description": release.css("p.latest-list_excerpt::text").get()
            }
        
        content = [{**dict_response} if KEYWORDS in words else {} for words in dict_response['title']]
        self.log("TESTANDO BABRBARBAR")