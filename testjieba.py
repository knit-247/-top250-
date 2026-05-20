import jieba                            #分词
from matplotlib import pyplot as plt    #绘图，数据可视化
from  PIL import Image
import numpy as np
import sqlite3

conn =sqlite3.connect('douban250.db')
cursor=conn.cursor()
sql='select summary from douban250'
data =cursor.execute(sql)
text=""
for item in data:
    text=text+item[0]
# print(text)
cursor.close()
conn.close()

