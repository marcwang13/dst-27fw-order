/* DESCENTE 27FW Early Buy 季節商品資訊（依 Early Buy 訂單資料整理）
   只放商品本身的資訊（材質、機能、版型）。不放任何價格、銷售目標、折扣、內部時程。
   season = 季節商品面板（右上「季節商品資訊」按鈕）。圖文版：卡片 pick 依條件自動帶該系列商品圖。 */
window.DST_STORY = {
  season: {
    title: '27FW Early Buy 季節商品資訊',
    lead: 'Early Buy 只開三類：TOUGH 機能上衣、CANON／D ESSENTIAL 羽絨、NEO／SWISS SKI GORE-TEX。TOUGH 5–6 月先到，CANON 羽絨 7 月，D ESSENTIAL 羽絨和 GORE-TEX 8 月。',
    sections: [
      {
        h: '上市節奏',
        note: '各款實際上市月以商品卡上的月份為準。',
        table: {
          head: ['月份', '系列', '品項'],
          rows: [
            ['5–6月', 'TOUGH', '短袖 T 恤、短袖 POLO，另有長袖 T 恤和長袖 POLO'],
            ['7月', 'CANON', '鵝絨外套（長版、短版）、鵝絨背心'],
            ['8月', 'D ESSENTIAL', '立領短版羽絨外套、羽絨背心'],
            ['8月', 'NEO／SWISS SKI', 'GORE-TEX 外套、背心、長褲']
          ]
        }
      },
      {
        h: '系列重點',
        cards: [
          { t: 'TOUGH', pick: [{ theme: 'TOUGH', n: 4 }], b: [
            'TOUGH 是 DESCENTE 的代表機能布：保型、耐用、吸濕速乾、有彈性。',
            '針織上衣為主，9 款：Essential、字樣、有領、背後圖案、Spirit 等短袖 T，加上 POLO 和滾邊 POLO。',
            '長袖 T 恤和長袖 POLO 各一款，換季可以接著賣。'
          ]},
          { t: 'CANON 鵝絨', pick: [{ theme: 'CANON', n: 4 }], b: [
            '鵝絨填充，外套分長版重磅、短版重磅、短版中量 PERTEX 三種，另有中量背心。',
            '多數款連帽可拆，帽子拆掉就是立領。',
            'PERTEX 表布款更輕，另有一款輕量 PERTEX 連帽短版。'
          ]},
          { t: 'D ESSENTIAL 羽絨', pick: [{ theme: 'D ESSENTIAL', n: 3 }], b: [
            '立領短版羽絨，中量填充，外套和背心兩種，好搭的基本款。',
            '輕量立領短版外套原表標示不建議下單。'
          ]},
          { t: 'NEO GORE-TEX', pick: [{ theme: 'NEO', n: 4 }], b: [
            'GORE-TEX 男款，長版外套、短版外套、外套、背心、長褲五款。',
            '多數用 GORE-TEX WINDSTOPPER，主打防風；短版外套是 GORE-TEX。'
          ]},
          { t: 'SWISS SKI GORE-TEX', pick: [{ theme: 'SWISS SKI', n: 1 }], b: [
            '短版 GORE-TEX 連帽防水外套，這批只有這一款。'
          ]}
        ]
      }
    ],
    foot: '內容依 Early Buy 訂單資料整理，只放商品資訊。'
  }
};
