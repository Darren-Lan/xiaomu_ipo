#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# @Author: xiaofangdong
# @Email: lanye.sale@gmai


import requests
import json
from bs4 import BeautifulSoup
import pandas as pd

headers = {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
    "Accept-Encoding": "gzip, deflate, br, zstd",
    "Accept-Language": "zh-CN,zh;q=0.9,en-US;q=0.8,en;q=0.7",
    "Cache-Control": "max-age=0",
    "Connection": "keep-alive",
    "Host": "basic.10jqka.com.cn",
    "If-Modified-Since": "Thu, 30 Apr 2026 00:58:42 GMT",
    "Sec-Ch-Ua": '"Google Chrome";v="147", "Not.A/Brand";v="8", "Chromium";v="147"',
    "Sec-Ch-Ua-Mobile": "?0",
    "Sec-Ch-Ua-Platform": '"Windows"',
    "Sec-Fetch-Dest": "document",
    "Sec-Fetch-Mode": "navigate",
    "Sec-Fetch-Site": "none",
    "Sec-Fetch-User": "?1",
    "Upgrade-Insecure-Requests": "1",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36"

}

url = "https://basic.10jqka.com.cn/api/stockph/popularity/top/"
r = requests.get(url, headers=headers)
result_ = pd.DataFrame(json.loads(r.text)['data']['list'])

a = result_  # 增加内容
a.rename(columns={"change": "涨幅", "change_reason": "行业", "change_section": "几天",
                  "change_days": "几板", "hot_rank_chg": "增长", "circulate_market_value": "市值"}, inplace=True)
a["市值"] = pd.to_numeric(a["市值"])
a["市值"] = round(a["市值"]/100000000, 2)  # 一亿，保留2位
result_ = a[["name", "涨幅", "行业", "几天", "几板",
             "市值", "price", "增长", "code", "hot_rank"]]

"""change                100 non-null object
change_days              100 non-null object
change_reason            100 non-null object
change_section           100 non-null object
change_type              100 non-null object
circulate_market_value   100 non-null object
code                     100 non-null object
hot_rank                 100 non-null int64
hot_rank_chg             100 non-null int64
market id                100 non-null object
name                     100 non-null object
price                    100 non-null object
stock_cnt                100 non-null int64
"""

pd.set_option('display.max_rows', None)  # 显示所有行，不省略
pd.set_option('display.max_columns', None)  # 显示所有列
pd.set_option('display.width', None)  # 不限制显示宽度
pd.set_option('display.max_colwidth', 20)  # 设置每列最大宽度
# print(result_)
output_str = str(result_)

with open('test.txt', mode='w', encoding='utf-8') as f:
    f.write(output_str)
print("数据已保存到 test.txt 文件中。")
