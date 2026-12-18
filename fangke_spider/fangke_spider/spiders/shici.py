# -*- coding: utf-8 -*-
"""
案例2：古诗文网唐诗三百首爬取 —— 教材 7.5 节 P184
    数据字段（按教材图 7-34）：诗词名称 name、作者 author、诗词正文 content
    重点：列表页 + 详情页的二次请求（scrapy.Request + meta 传参 + 回调 parse_detail）

运行命令：scrapy crawl tangshi -o ts.csv
说明：教材原案例从 http://www.bspider.top/gushiwen/ts 取列表链接，
     再拼接 http://www.bspider.top + 详情页相对地址发送二次请求。
     本案例按教材图 7-28/7-30/7-34 还原为本地页面（pages/shici/），
     通过 file:// 读取，URL 拼接逻辑与教材一致，可离线重复运行。
"""

import os
import re
import scrapy
from fangke_spider.items import ShiciItem


class TangshiSpider(scrapy.Spider):
    name = "tangshi"  # 爬虫名称（教材运行命令 scrapy crawl tangshi）

    BASE_DIR = os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "..", "..", "pages", "shici")
    ).replace("\\", "/")
    start_urls = ["file:///" + BASE_DIR + "/gushiwen_ts.html"]

    # ============ 列表页解析函数，解析诗词名称、作者 ============
    def parse(self, response):
        # 提取包含诗词名称和作者的标签（//div[@class='typecont']/span），进行循环遍历
        for row in response.xpath("//div[@class='typecont']/span"):
            item = ShiciItem()

            url = row.xpath("a/@href").get()          # 提取详情页 URL 地址
            url = response.urljoin(url)               # 拼接为可访问的完整地址
            item["name"] = row.xpath("a/text()").get()   # 提取诗词名称

            author = row.xpath("text()").get()        # 获取作者信息
            # 对作者信息进行清洗，去掉括号部分
            if author is not None:
                author = author.replace("（", "").replace("）", "")
                author = author.replace("(", "").replace(")", "").strip()
            item["author"] = author

            # 向详情页发送请求，并传递数据
            # 请求完成，通过回调函数 self.parse_detail 完成详情页的解析
            yield scrapy.Request(url, meta={"item": item}, callback=self.parse_detail)

    # ============ 详情页解析函数，提取诗词正文 ============
    def parse_detail(self, response):
        item = response.meta["item"]   # 接收列表页传递的诗词名称和作者
        content = response.xpath("string(//div[@class='contson'])").get()  # 提取诗词正文

        # 对诗词正文进行清洗，去掉换行符、空白字符
        if content is not None:
            content = re.sub(r"\n|\s", "", content)   # \s 为空白字符的正则表达式
            item["content"] = content

        yield item
