# 引用カードの背景画像

引用カードの背景。引用の文字は必ずスクリプトが描くので、**背景画像に文字を入れない。**

レイアウトは2通り：

- `--layout full`（全面）：画像をカード全面に敷いて暗めに落とし、引用を白い文字で中央に置く。`--font serif` で明朝にもできる
  `python3 scripts/make_card.py "<引用>" "<タイトル>" cards/YYYY-MM-DD.png --bg backgrounds/<ファイル> --layout full`
- `--layout split`（分割・既定）：左に紙色の面と引用、右の約45%に画像

## 画像の条件

- 文字・ロゴ・透かしなし
- full 用は横長 16:9、split 用は 1:1 か 4:5。短辺 1000px 以上。PNG か JPG
- full 用は、中央の帯に文字が乗る。全体に暗め・落ち着いた地（水面、夜の街、霧など）にして、主役は小さく
- split 用は、主役を中央〜やや右に。左端は紙色にぼかして溶かすので、大事なものを置かない
- ファイル名：`bg-<番号>-<短い説明>.png`（例：`bg-01-window.png`）

## トーン＆マナー（massa 指定・2026-12-02）

- 思索・思想・思考を感じるアイテム
- 人は見せるが、後ろ姿・斜め後ろ・シルエットの横顔など、顔が見えず想像が働く見せ方
- 色彩豊かな部分と、落ち着いた部分が混在する
- 実写感は低め
- ごちゃごちゃしない

## 方向性の更新（2026-12-02）

massa が見本として示したのは、全面の写真（暗いティールの水面を、ボートを漕ぐ人たちを真上から写したもの）に、白い太字の一文が乗ったスライド。
→ 既定は `full`。人は「遠く・小さく・真上や後ろから」写し、人物の肖像ではなく、記事の考え方を表す比喩（漕ぎ手がそろう＝方向をそろえる、など）として入れる。

### full 用プロンプト

共通部分：

```
Cinematic wide shot, 16:9, dark and calm overall tone (deep teal, slate, charcoal) with one small area of rich color.
People appear small in the frame, seen from far away, from above, or from behind; no faces visible.
The scene works as a visual metaphor. Simple composition, large empty areas in the center for text.
Muted film photography or soft painterly style, not hyper-real. No text, no letters, no logos, no watermark.
```

場面の例（記事のテーマに合わせて選ぶ）：

1. `Aerial top-down view of a rowing crew on dark teal water, long pale wake.`（方向をそろえる・組織）
2. `Aerial view of a lone person walking across a vast empty plaza at dusk, long shadow, one warm lit window.`（選択・孤独な判断）
3. `A small figure standing at a fork in a misty forest path seen from far behind, one path lit by warm light.`（戦略・選択）
4. `Top-down view of a single sailboat on deep blue sea, wind ripples, a band of sunset color on one edge.`（航路・ポジショニング）
5. `A person seen from behind at the edge of a quiet harbor at night, city lights reflected in colors on the water.`（市場・見通し）
6. `Aerial view of a long bridge over dark water with a few tiny pedestrians, one section lit warm.`（つなぐ・接続）
7. `Seen from far behind, a person on a hill looking at a valley of fog, first light coloring the horizon.`（将来・オプション）
8. `High-angle view of a chess-like grid of city rooftops at blue hour, one rooftop garden in vivid color.`（競争環境）

## split 用プロンプト（Imagine AI / Runway など）

共通部分（毎回これを付ける）：

```
Minimal painterly illustration, low realism, soft gouache and watercolor texture with visible paper grain.
A single person, face not visible, quietly thinking.
One area of rich color (warm ochre, coral, deep teal light); the rest calm and muted (slate blue, warm grey).
Simple composition, generous negative space, subject placed center-right.
No text, no letters, no logos, no watermark. Aspect ratio 4:5.
```

場面（どれか1つを足す）：

1. `Seen from behind, sitting by a tall window, colored evening light pouring in, an open book on the lap.`
2. `Three-quarter back view, standing before a large abstract painting of bold color fields.`
3. `Backlit silhouette profile at a desk, a notebook and a fountain pen, a warm desk lamp as the only color.`
4. `Seen from behind, walking down a quiet library aisle, one shelf glowing with colorful book spines.`
5. `Sitting on a bench seen from behind, facing a wide horizon of layered colorful sky, the foreground muted.`
6. `Silhouette profile looking up at a constellation of thin glowing lines and dots, like a map of ideas.`
7. `Over-the-shoulder view of hands resting on a blank page, a single colored ink stroke across it.`
8. `Seen from behind at a chessboard by a window, mid-thought, one beam of colored light on the board.`

うまくいかないとき：顔が出る → `back view, face hidden` を強める／文字が出る → `no text` を前に出す／写真っぽい → `flat painterly, illustration` を足す。

## 選び方（運用に入れる場合の案）

- 記事ごとに合う1枚を選ぶ。同じ背景が7日以内に続かないようにする
- `--focus`（0=左寄せ〜1=右寄せ）で切り抜き位置を調整し、人物が切れないようにする
