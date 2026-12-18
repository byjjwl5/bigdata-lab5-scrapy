# -*- coding: utf-8 -*-
"""定义需要采集的数据结构（Item 实体类）"""

import scrapy


class ShellsItem(scrapy.Item):
    """案例1 贝壳网（重庆新房）房源信息
    教材 7.4 节要求字段：楼盘名称、地址、每平方米均价、总房价"""
    house = scrapy.Field()        # 楼盘名称
    address = scrapy.Field()      # 楼盘地址
    avg_price = scrapy.Field()    # 每平方米均价（元/㎡）
    total_price = scrapy.Field()  # 总房价（万元/套）


class ShiciItem(scrapy.Item):
    """案例2 古诗文网唐诗三百首：诗词名称、作者、诗词正文
    教材 7.5 节图 7-34 的输出字段：name、author、content"""
    name = scrapy.Field()     # 诗词名称
    author = scrapy.Field()   # 作者
    content = scrapy.Field()  # 诗词正文
