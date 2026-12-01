# 引用カードの背景画像

`scripts/make_card.py --bg backgrounds/<ファイル>` で、カードの右側（約45%）に敷く背景。
左側は紙色の面になり、引用の文字はスクリプトが描く。**背景画像に文字を入れない。**

## 画像の条件

- 文字・ロゴ・透かしなし
- 縦横比は 1:1 か 4:5（縦長寄り）。短辺 1000px 以上。PNG か JPG
- 主役（人物）は画面の中央〜やや右に。左端はカードの紙色にぼかして溶かすので、大事なものを置かない
- ファイル名：`bg-<番号>-<短い説明>.png`（例：`bg-01-window.png`）

## トーン＆マナー（massa 指定・2026-12-02）

- 思索・思想・思考を感じるアイテム
- 人は見せるが、後ろ姿・斜め後ろ・シルエットの横顔など、顔が見えず想像が働く見せ方
- 色彩豊かな部分と、落ち着いた部分が混在する
- 実写感は低め
- ごちゃごちゃしない

## プロンプト（Imagine AI / Runway など）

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
