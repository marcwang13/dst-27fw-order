REPO='/home/claude/dst-27fw-order'; KEY='dst-27fw-eb'
TITLE='DESCENTE 27FW Early Buy 系列樹狀圖'; WM='DESCENTE'; H1='27FW Early Buy 系列樹狀圖'
LINK='https://marcwang13.github.io/dst-27fw-order/'; PDF='DESCENTE_27FW_EarlyBuy_系列樹狀圖.pdf'
ROOT='DESCENTE 27FW'; ROOTSUB='Early Buy'; COLS=1
SALES_BRAND='DESCENTE'; SALES_CHAINS=('直營','動力','雷根')
FOOT='資料來源：DESCENTE 27FW Early Buy 訂貨系統，2026/12 版。品類銷售佔比＝WHL 系統直營門市＋經銷（動力、雷根）2025/12–2026/11。建議售價＝台灣建議售價（NTD）。角色標籤為艾盟仕內部判斷，供選貨參考。'
def series(x): return x['theme'] if x['theme']!='SWISS SKI' else 'SWISS SKI GORE-TEX'
def intro(name,v): return ''
BOOKS=[dict(k='app',t='服裝',sub='Early Buy',season='27FW',col='#0a3f94',mc='APP',lines=[
  dict(name='上衣 TOUGH',match=lambda x:x['sheet']=='上衣 TOUGH',t='招牌 TOUGH 布短袖、POLO 與長袖，長銷基本盤。'),
  dict(name='羽絨',match=lambda x:x['sheet']=='羽絨',t='CANON 鵝絨與 D ESSENTIAL 羽絨，冬季外套主力。'),
  dict(name='GORE-TEX',match=lambda x:x['sheet']=='GORE-TEX',t='NEO GORE-TEX／WINDSTOPPER 外套與 SWISS SKI 防水外套。'),
])]
P={
'TOUGH':dict(role='長銷基本',pos='T 恤佔去年服裝銷售 4 成以上，TOUGH 短袖、POLO 是穩定補量的基本款。',intro='DESCENTE 招牌 TOUGH 布（吸濕排汗、彈性、保型）短袖T、短袖 POLO 與長袖款。',key='TOUGH 短袖T、短袖 POLO'),
'D ESSENTIAL':dict(role='主力',pos='外套佔去年服裝銷售約 2 成，D ESSENTIAL 羽絨是冬季外套的走量款。',intro='D ESSENTIAL 羽絨外套、輕量羽絨與羽絨背心。'),
'CANON':dict(role='高單形象',pos='鵝絨高單外套，形象陳列與冬季高單客群。',intro='CANON 鵝絨填充羽絨外套、輕量羽絨與背心。'),
'NEO':dict(role='高單形象',pos='GORE-TEX 機能外套，冬季形象款，少量深度。',intro='NEO 系列 GORE-TEX、WINDSTOPPER 防風外套、背心與長褲。'),
'SWISS SKI GORE-TEX':dict(role='試單觀察',pos='只有一款，SWISS SKI GORE-TEX 防水外套，建議少量試單。',intro='SWISS SKI GORE-TEX 防水外套。'),
}
