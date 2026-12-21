# DESCENTE 27FW Early Buy 下單指南
# ★ 銷售主力＝專賣店 DESCENTE 2025/12–2026/11 賣最好的 TOUGH、D ESSENTIAL；☆ 銷售推薦＝其次（只寫佔比）。
import os, runpy
_here = os.path.dirname(os.path.abspath(__file__))
WHY_STATS = runpy.run_path(os.path.join(_here, '../dst_why.py'))['WHY_STATS']
ROOT_REL = '../../..'
TREE = 'tree'
OUT = 'guide/index.html'
TITLE = 'DESCENTE 27FW Early Buy 下單指南'
WM = 'DESCENTE'
H1 = '27FW Early Buy 下單指南'
SUB = 'Early Buy 經銷訂貨'
DEADLINE = ''
ACC = '#0a3f94'
G1, G2 = '★ 銷售主力', '☆ 銷售推薦'
L1 = '專賣店賣最好的系列，這季照樣有'
L2 = '依專賣店過往銷售挑出的好賣款'
GR = {
 'SS323UTS71': [1, 'TOUGH 系列佔服裝銷量約 14%，Essential 短 T 是最基本的一款。'],
 'SS323UTS73': [1, 'TOUGH 字樣短 T，T 恤佔服裝銷售 4 成以上。'],
 'SS323UPS71': [1, 'TOUGH 短袖 POLO，上班、運動都能穿。'],
 'SS423UDJO1': [1, 'D-ESSENTIAL 是服裝主力線，中量短版羽絨冬天走量。'],
 'SS423UDVO1': [1, 'D-ESSENTIAL 羽絨背心，秋冬疊穿好搭。'],
 'SS323UTS75': [2, 'TOUGH Spirit 短 T，換季補量。'],
 'SS323UTL71': [2, 'TOUGH Essential 長袖 T，秋冬基本款。'],
 'SS323UPL81': [2, 'TOUGH 長袖 POLO，入秋換季。'],
 'SS323UPS72': [2, 'TOUGH 滾邊短袖 POLO。'],
}
WHY = dict(short='運動的人變多', h2='為什麼值得下：運動的人變多，買運動服飾的錢也最多', stats=WHY_STATS,
  concl='運動的人一年比一年多，運動服飾是運動消費裡最大的一塊。Early Buy 先把 TOUGH 基本款和冬季羽絨排好，旺季前就有貨。')
OURS = dict(short='去年 4 個重點', h2='專賣店賣得好的是什麼', lead='DESCENTE 服裝在專賣店的銷售，2025/12–2026/11。挑出會影響這次下單的 4 點。',
  pts=[('43%', 'T 恤佔服裝銷售 4 成以上，是第一大品類。', 'TOUGH 短 T 每個顏色都要有。'),
       ('14%', 'TOUGH 一個系列就佔服裝銷量約 14%。', 'TOUGH 短 T、POLO、長袖成套下。'),
       ('22%', '外套佔服裝約 2 成，冬天靠羽絨。', 'D-ESSENTIAL 羽絨外套＋背心先下。'),
       ('形象', 'CANON 鵝絨、NEO GORE-TEX 是品牌的冬季高單形象。', '每店挑 1–2 款做形象陳列。')])
HOW = {
 'TOUGH': '基本款，短 T、POLO、長袖成套下足。',
 'D ESSENTIAL': '冬季羽絨走量款，外套＋背心先下。',
 'CANON': '鵝絨高單形象，每店 1–2 款。',
 'NEO': 'GORE-TEX 機能外套，形象陳列。',
 'SWISS SKI GORE-TEX': '滑雪客群形象款。',
}
STORES = [
 ('品牌專賣店', 'DESCENTE 專賣店', ['★ 銷售主力全下。', 'CANON、NEO 做冬季形象。', 'TOUGH 每色都有。']),
 ('運動多品牌店、百貨櫃', '跟其他運動品牌放同一區', ['TOUGH 短 T、POLO 先下。', 'D-ESSENTIAL 羽絨背心好入手。']),
 ('戶外、滑雪客群店', '冬季機能需求', ['NEO GORE-TEX、SWISS SKI 為主。', 'CANON 鵝絨做高單。']),
]
CHECK = ['★ 銷售主力有沒有排進去？', 'TOUGH 短 T 每色都有。', '冬季羽絨有排。', '尺寸下在主力碼。']
