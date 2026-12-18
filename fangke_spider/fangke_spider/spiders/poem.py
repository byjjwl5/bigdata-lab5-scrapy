# -*- coding: utf-8 -*-
"""
案例2：古诗文网《唐诗三百首》目录爬取
教材第7.5节 P185

运行命令：scrapy crawl poem
"""

import re
import scrapy
from fangke_spider.items import PoemItem


class PoemSpider(scrapy.Spider):
    name = "poem"                        # 爬虫名称
    allowed_domains = ["bspider.top"]    # 允许爬分的域名
    start_urls = ["http://www.bspider.top/gushiwen/ts"]  # 起始 URL

    def parse(self, response):
        """解析回调函数：按体裁分类，遍历每首诗词的 span 节点"""
        # XPath: 每个 typecont 区块对应一种体裁（五言绝句、七言律诗等）
        blocks = response.xpath('//div[contains(@class, "typecont")]')
        count = 0

        for block in blocks:
            # 体裁名称：bookMl 容器内 strong 标签文本
            category = block.xpath('.//div[contains(@class, "bookMl")]/strong/text()').get(default="").strip()

            # 每首诗：typecont 下的 span，内含 a 链接（诗名）和 (作者)
            for span in block.xpath('./span[a]'):
                title = span.xpath('./a/text()').get(default="").strip()
                url = span.xpath('./a/@href').get(default="").strip()

                # 作者位于 a 标签之后的"(作者)"文本中，用正则提取括号内内容
                full_text = "".join(span.xpath('text()').getall())
                author_match = re.search(r"[（(]([^）)]+)[）)]", full_text)
                author = author_match.group(1).strip() if author_match else ""

                if title:
                    item = PoemItem()
                    item["category"] = category
                    item["title"] = title
                    item["author"] = author
                    item["url"] = response.urljoin(url)
                    count += 1
                    yield item

        self.logger.info(f"共采集 {count} 首唐诗")
