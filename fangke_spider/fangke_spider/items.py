# -*- coding: utf-8 -*-
"""定义需要采集的数据结构（Item 实体类）"""

import scrapy


class ShellsItem(scrapy.Item):
    """案例1 贝壳网房源信息：楼盘名称、地址、房价"""
    house = scrapy.Field()     # 楼盘名称
    address = scrapy.Field()   # 楼盘地址
    price = scrapy.Field()     # 房价（元/㎡）


class PoemItem(scrapy.Item):
    """案例2 唐诗三百首：体裁、诗名、作者、详情链接"""
    category = scrapy.Field()  # 体裁（五言绝句、七言律诗等）
    title = scrapy.Field()     # 诗词标题
    author = scrapy.Field()    # 作者
    url = scrapy.Field()       # 详情页链接
