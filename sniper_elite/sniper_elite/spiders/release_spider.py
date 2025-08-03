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

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept-Language': 'en-US,en;q=0.9',
    'Referer': 'https://www.google.com/',
}

class ReleaseSpider(scrapy.Spider):
    name = "releases"
    allowed_domains = ["sniperelite.com"]

    async def start(self):        
        for url in URLS:
            yield scrapy.Request(url=url, headers=headers, callback=self.parse)

    def parse(self, response): 
        lst_response = []
        for release in response.css("div.latest-list_meta"):
            lst_response.append({
                "title": release.css("h3.latest-list_title::text").get(),
                "date": release.css("span.latest-list_date::text").get(),
                "description": release.css("p.latest-list_excerpt::text").get()
            })       
        
        content = [
            send_email(item['title'], item['description']) 
            for item in lst_response
            if any(
                keyword.lower() in item.get('title', '').lower()
                for keyword in KEYWORDS
            )
        ]
