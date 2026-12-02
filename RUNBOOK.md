# note → X / LinkedIn 日次投稿 運用手順（RUNBOOK）

毎朝の予約タスクがこの手順に従って、その日の投稿（X と LinkedIn の2本）をBufferに**下書き**として登録し、massa にチャットで承認を依頼する。
**massa がそのセッションで明確に OK と返すまで、Claude はキュー登録・予約・即時投稿を絶対にしない。**（massa が Buffer アプリで自分で承認することもある）

## 固定情報

- note：https://note.com/telos_eros_ethos （RSS：https://note.com/telos_eros_ethos/rss）
- Buffer 組織「My organization」：`6b07675f5098443dec0a2c3d`
- Buffer チャンネル（X / @masitango）：`6b07682d8541f09ecba525a7`
- Buffer チャンネル（LinkedIn / Masahito Namiki）：`6b0f5fb08541f09ecb12fa26`（2026-12-02 追加）
- 投稿時刻：毎日 12:15 JST（X・LinkedIn とも。承認された下書きをこの時刻に予約する）
- 画像置き場：このリポジトリ `masitango-star/note-x-cards` の `cards/`
- 投稿履歴：このリポジトリの `history.csv`
- 日付は常に JST で扱う

## 手順

1. **重複防止**：Buffer の `list_posts`（status: draft, scheduled。X と LinkedIn の両チャンネル）と `history.csv` を見て、今日の日付の投稿が既にあれば何もせず終了する（片方だけある場合は、ない方だけ作る）。
2. **形式を決める（A/Bテスト）**：`(今日 − 2026-11-26)` の日数が偶数なら `link`、奇数なら `thread`。
3. **記事を選ぶ**：RSS を取得し、次の優先順で1本選ぶ。
   - まだ一度も紹介していない記事（新着を最優先）
   - 次に、紹介回数が少なく、最後に紹介した日が古い記事
   - 直近14日に紹介した記事は避ける（記事が足りないときだけ緩める）
   - 固定記事「自己紹介 vol.1」は対象外
4. **本文を読む**：記事URLを取得して本文を読む。引用は必ず本文から**原文のまま**取る。
   - 1〜2文、全角で25〜60字程度。文の途中で切らない（文単位で短くするのは可）
   - `history.csv` で同じ記事に使った引用は使わない
   - 記事の主張が伝わる一文を選ぶ（前置きや接続の文は避ける）
5. **投稿文を作る**（ハッシュタグ・絵文字・煽り文句は使わない。体言止めや問いで締める massa の論考の文体に合わせる）
   - 書く前に `COPY_GUIDE.md` を全文読み、その原則と「形式ごとの型」に沿って書く。書いた後は「点検リスト」を1項目ずつ通し、引っかかったら直す。引用（原文のまま）は指針で言い換えない。
   - `link` 形式（1投稿）：
     ```
     <記事の一節（原文のまま）>

     <記事が投げかける問い・要点を1〜2文>

     ▼note「<記事タイトル>」
     <記事URL>
     ```
     URL込みで X の上限（日本語140字相当、URLは23字換算）に収める。
   - `thread` 形式（2投稿）：
     - 1投稿目：記事の問題提起を2〜3文で（引用カードの文と同じ文は使わない）＋引用カード画像
     - 2投稿目：`続きはnoteで▼` ＋ 改行 ＋ `「<記事タイトル>」` ＋ 改行 ＋ `<記事URL>`
6. **引用カード（thread の日のみ）**：
   - `python3 scripts/make_card.py "<引用>" "<記事タイトル>" cards/YYYY-MM-DD.png`
   - 出来上がった画像を Read で目視確認。単語の途中で改行されて不自然なら、引用に `\n`（実際の改行）を入れて再生成する。**文字そのものは変えない。**
   - commit して push。画像URLはキャッシュ回避のため**コミットIDで固定した** raw URL を使う：
     `https://raw.githubusercontent.com/masitango-star/note-x-cards/<commit SHA>/cards/YYYY-MM-DD.png`
   - `curl` で 200 が返ることを確認してから Buffer に渡す。
   - 代替テキスト（altText）：`引用：<引用>（note「<記事タイトル>」並木将仁）`
7. **Buffer に下書き登録**：`create_post` を `saveToDraft: true`、`schedulingType: automatic` で呼ぶ。
   - thread 形式は `text` に1投稿目、`metadata.twitter.thread` に2投稿すべて（1投稿目に画像）を入れる。
   - `mode`・`dueAt` は指定しない。**キュー登録・即時投稿は絶対にしない。**
7b. **LinkedIn の下書き**：X と同じ記事・同じ引用で、LinkedIn チャンネルに `create_post`（`saveToDraft: true`、`schedulingType: automatic`、`mode`・`dueAt` なし）を1本作る。本文は形式に関係なく下の型。添付は X の形式に合わせて日替わりにする（2026-12-02 massa 決定。LinkedIn でも「リンクプレビュー」と「引用カード」を比べる）：
   - **link の日**：画像なし。`metadata.linkedin.linkAttachment` を必ず明示する（指定しないとプレビューが付かない）。`url`＝記事URL、`title`＝記事ページの og:title、`description`＝og:description の冒頭から文単位で40〜80字、`thumbnail`＝og:image。
   - **thread の日**：手順6で作った引用カードを `assets` に付ける（X と同じコミットID固定の raw URL・同じ altText）。`linkAttachment` は付けない（画像と併用できない）。URL は本文末尾の文字リンクのみ。
   - 引用カードの生成・push に失敗して X を link 形式にした日は、LinkedIn も link の日の扱いにする。
     ```
     <記事の一節（原文のまま。X と同じ引用）>

     <論考の出発点・背景を1〜2文（です・ます調）>

     <この論考で何を考えたかを1〜2文。結論そのものは書かない>

     <X と同じ趣旨の問いを、です・ます調で1文>

     ▼note「<記事タイトル>」
     <記事URL>
     ```
   - 全体で250〜450字程度。`COPY_GUIDE.md` の原則・使わない語・点検リストを同じように通す（ハッシュタグ・絵文字なし）。
   - 記事に読者向けの付録（シミュレーター等）があれば、事実として一文で触れてよい。
   - 作例：2026-12-02 の LinkedIn 投稿（Buffer ID `6b0f60135cc14d2c86aaf14a`）。
8. **履歴を記録**：`history.csv` に1行追記（date, format, article_url, article_title, quote, buffer_post_id, note）して commit・push。`buffer_post_id` は X の ID。LinkedIn の ID は note 欄に `LinkedIn:<ID>` と書く（紹介回数を二重に数えないよう、行は1日1行のまま）。
9. **承認依頼**：最後のメッセージで、massa に承認を依頼する。
   - 冒頭に「今日（M/D）12:15予定｜<形式>＋LinkedIn」
   - 各投稿の本文を全文そのまま見せる（X：thread なら1投稿目・2投稿目を分けて。続けて LinkedIn）
   - thread の日は引用カード画像を SendUserFile で添付して見せる
   - 「このままで良ければOK、直したいところがあれば修正内容を教えてください」で締める（X だけ・LinkedIn だけの OK もありうると添える）

## 承認を受けたとき（同じセッションで massa が返信してきた場合）

- OK は投稿ごとに扱う。「OK」だけなら X と LinkedIn の両方、「X はOK」なら X だけを予約し、もう一方は下書きのまま返事を待つ。
- **OK（🙆‍♀️ や「いいよ」なども含む明確な了承）**：`edit_post` でその下書きを `mode: customScheduled`、`dueAt: <当日>T12:15:00+09:00`、`saveToDraft: false` にして予約する。`create_post` に draftId を渡す方法は下書きが重複して残るので使わない。予約後に `list_posts` で予約済みになったこと・下書きが残っていないことを確認し、「12:15に予約しました」と一言返す。
- **修正の指示**：`edit_post` で本文（thread なら outer text と `metadata.twitter.thread` の全投稿）を直し、直した全文を見せてもう一度 OK をもらう。引用カードの文を変える場合は画像を作り直し、新しいコミットIDのURLで差し替える。
- **12:15 を過ぎてから OK が来た**：その日の投稿は見送るか、すぐ後の時刻にするかを massa に聞く（勝手に即時投稿しない）。
- **返信がない**：何もしない。下書きは Buffer に残るだけで投稿されない。
- 承認はその日のその投稿だけに有効。過去の OK を別の日の投稿に流用しない。

## 失敗時

- 画像の生成・push・URL確認のどれかに失敗した → その日は `link` 形式で下書きを作り、`history.csv` の note 欄に理由を書く。報告でも一言伝える。
- LinkedIn だけ失敗した（チャンネルが切れている等） → X は通常どおり進め、報告で LinkedIn が作れなかったことと理由を伝える。
- Buffer の呼び出しが失敗した → 1回だけ再試行。それでも駄目なら、作った投稿文を報告に載せて終了（massa が手で入れられるように）。
- RSS や記事本文が取れない → 1回再試行。駄目なら履歴にある過去の記事と引用を使い回さず、報告で状況を伝えて終了。

## A/Bテストの評価（2026-12-10 以降）

- 2026-12-10 以降の実行では、下書き作成に加えて、2026-11-26 以降に送信済みの投稿の数字を `list_posts`（includeMetrics: true）で取り、`link` と `thread` の平均（表示回数、エンゲージメント、リンククリックなど取れる指標）を比べて報告の末尾に短く添える。
- 形式の切り替えは massa が決める。決まるまでは日替わりを続ける。
- LinkedIn も同じ日替わり（link の日＝リンクプレビュー、thread の日＝引用カード画像）なので、X と LinkedIn をそれぞれ別に、形式ごとの平均を比べる。LinkedIn は 2026-12-02 開始（12-02 分はプレビューを後から付けた）。
