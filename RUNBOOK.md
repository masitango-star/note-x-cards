# note / サイト → X / LinkedIn 投稿 運用手順（RUNBOOK）

平日（月〜金）の朝の予約タスクがこの手順に従って、その日の投稿を Buffer に**下書き**として登録し、massa にチャットで承認を依頼する。
X は平日毎日1本。LinkedIn は週2本まで、条件を満たす日だけ作る（2026-12-03 massa 決定）。
**massa がそのセッションで明確に OK と返すまで、Claude はキュー登録・予約・即時投稿を絶対にしない。**（massa が Buffer アプリで自分で承認することもある）

## 固定情報

- note：https://note.com/telos_eros_ethos （RSS：https://note.com/telos_eros_ethos/rss）
- Facebook は当面 massa が手で運用する（Buffer にはつながない。2026-12-03 massa）。
- 会社サイト（ニュース・活動情報）：https://telos-eros-ethos.com/about/information/ （メディア掲載・書籍・お知らせ。今後 note 以外の情報が増える）
- Buffer 組織「My organization」：`6b07675f5098443dec0a2c3d`
- Buffer チャンネル（X / @masitango）：`6b07682d8541f09ecba525a7`
- Buffer チャンネル（LinkedIn / Masahito Namiki）：`6b0f5fb08541f09ecb12fa26`（2026-12-02 追加）
- Buffer タグ（2026-12-03 作成。下書きを作るとき必ず付ける）：
  - `形式:link` `6b10be41b7b97943bf878fd6` ／ `形式:thread` `6b10be42612a287985b15f9e`
  - `初回` `6b10be420d55688b379f810d` ／ `再紹介` `6b10be420d55688b379f811f`
  - `素材:note` `6b10be4329c7a3183cb74380` ／ `素材:サイト` `6b10be435fcd2322a7eea3f7`
- 投稿日：平日（月〜金）のみ。投稿時刻：12:15 JST（X・LinkedIn とも。承認された下書きをこの時刻に予約する）
- 画像置き場：このリポジトリ `masitango-star/note-x-cards` の `cards/`
- 記録ファイル（このリポジトリ）：
  - `history.csv`：投稿履歴（1日1行）
  - `metrics.csv`：投稿ごとの成績（送信7日後の値）
  - `site_items.csv`：会社サイトのニュース・活動情報の一覧と、紹介済みかどうか
  - `note_stats.csv`：note のアクセス状況（massa が月1回くれるダッシュボードの写し）
- 日付は常に JST で扱う

## 手順

0. **曜日と休止期間の確認**：今日（JST）が土日、または休止期間なら何もせず終了する（通知もしない）。
   - 休止期間：2026-12-29〜2027-01-04（年末年始。2026-12-03 massa 決定）
1. **重複防止**：Buffer の `list_posts`（status: draft, scheduled。X と LinkedIn の両チャンネル）と `history.csv` を見て、今日の日付の投稿が既にあれば何もせず終了する（片方だけある場合は、ない方だけ作る。ただし LinkedIn は手順3bの条件を満たすときだけ）。
2. **形式を決める（X の A/B テスト）**：`(今日 − 2026-11-26)` の日数が偶数なら `link`、奇数なら `thread`。
3. **X の記事を選ぶ**：RSS を取得し、次の優先順で1本選ぶ。
   - まだ一度も紹介していない記事（新着を最優先）
   - 公開から7日以内の新着は、引用と切り口を変えて週2〜3回まで出してよい（新着を手厚くする）
   - それ以外は、紹介回数が少なく、最後に紹介した日が古い記事。1記事の紹介は月2回まで
   - 直近14日に紹介した記事は避ける（新着と、記事が足りないときだけ緩める）
   - 固定記事「自己紹介 vol.1」は対象外
3b. **LinkedIn を作るか決める**：その週（月〜金）に LinkedIn で予約・送信・下書きになっている本数を数え、2本以上なら作らない。2本未満なら、次のどれかに当てはまる日だけ1本作る（同じ日に複数当てはまれば上から1つ。残りは翌平日に回す）。
   - (a) **サイトの新着**：会社サイトのニュース・活動情報に、`site_items.csv` で未紹介（introduced が空）の項目がある。→ その項目を紹介する（手順7c）。
   - (b) **note の新着**：X が note の新着を初めて紹介する日。→ X と同じ記事・同じ引用で作る（手順7b）。
   - (c) **木曜の時点で、その週の LinkedIn が0本**。→ X と同じ記事で作る（手順7b）。
   - サイトの確認：カテゴリ別の RSS 3本を `curl` で取得する（2026-12-03 にドメイン許可済み。どれも WordPress の RSS、pubDate は UTC なので JST に直す）。
     - お知らせ：https://telos-eros-ethos.com/info-category/news/feed/
     - メディア関連：https://telos-eros-ethos.com/info-category/media/feed/
     - 書籍：https://telos-eros-ethos.com/info-category/books/feed/
     - サイト全体の「最新情報」フィード（/about/information/?feed=rss2）は壊れていて使えない。各項目のリンクはサイト内の紹介ページなので、外部記事の URL はそのページ本文か、一覧ページ https://telos-eros-ethos.com/about/information/ から取る。
   - 項目を `site_items.csv` と照らす（タイトルで照合）。新しい項目は1行追加する（site_status＝掲載済み）。「掲載予定」の行がサイトに載ったら site_status を「掲載済み」に、site_date をサイトの日付に直す。RSS が取れなければ一覧ページを読む。それも駄目なら (a) は飛ばして報告で伝える。
   - `site_items.csv` で site_status が「対象外」の項目は紹介しない（例：セイコー アストロンのタイアップ2本。2026-12-03 massa）。
   - 日経クロストレンドは、並木将仁の名前が出る記事（著者ページ https://xtrend.nikkei.com/authors/19/00283/ の記事）を紹介する（2026-12-03 massa）。xtrend.nikkei.com は自動では読めない（robots・プロキシで拒否）ので、タイトルと概要はサイトの紹介ページから取り、本文未読として扱う。
   - 古い記事（インターブランド時代の取材など）は、新しい項目より後に回す。紹介文では肩書が記事当時のもの（インターブランドジャパン CEO）であることがわかるよう、「前職時代の取材」などと一言添える（2026-12-03 massa 了承）。紹介するかどうか迷う項目は、下書きを作る前に報告で massa に聞く。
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
7. **Buffer に下書き登録（X）**：`create_post` を `saveToDraft: true`、`schedulingType: automatic` で呼ぶ。`tagIds` に形式・初回/再紹介・素材のタグを付ける。
   - thread 形式は `text` に1投稿目、`metadata.twitter.thread` に2投稿すべて（1投稿目に画像）を入れる。
   - `mode`・`dueAt` は指定しない。**キュー登録・即時投稿は絶対にしない。**
7b. **LinkedIn の下書き（note 記事）**：手順3bで (b)(c) に当たる日だけ。X と同じ記事・同じ引用で、LinkedIn チャンネルに `create_post`（`saveToDraft: true`、`schedulingType: automatic`、`mode`・`dueAt` なし、X と同じ考え方のタグ）を1本作る。本文は形式に関係なく下の型。添付は X の形式に合わせる（2026-12-02 massa 決定。LinkedIn でも「リンクプレビュー」と「引用カード」を比べる）：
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
7c. **LinkedIn の下書き（サイトの項目）**：手順3bで (a) に当たる日だけ。タグは `素材:サイト` と `初回`（形式タグは付けない）。
   - 手本は massa が手で書いた過去の LinkedIn 投稿（Buffer で status: sent、via: network のもの。寄稿・取材の紹介）。構成：その記事が扱う問いを1〜2文 → 媒体名と、寄稿か取材か → 何を整理・話したかを2〜3文 → 誰に、どう読んでほしいか → 記事タイトルとURL（有料・会員限定ならその旨を一行）。です・ます調、300〜500字、ハッシュタグ・絵文字なし。
   - 記事を読めた範囲のことだけを書く。有料で本文が読めないときは、タイトルと公開されている導入部分から書ける範囲にとどめ、報告で「本文未読」と伝える。massa 本人の気持ち（「うれしいです」等）は、massa の過去投稿にある言い回しの範囲で控えめに。
   - 取材記事は取材してくれた媒体・記者への感謝を一言入れてよい（過去投稿の型）。
   - リンクプレビュー：`metadata.linkedin.linkAttachment` に記事の url・og:title・og:description（40〜80字）・og:image を明示する。og が取れなければ付けない。
   - 下書きを作ったら `site_items.csv` の introduced に `LinkedIn YYYY-MM-DD（Buffer ID）` と書く。
8. **成績を記録**：Buffer の `list_posts`（status: sent、`includeMetrics: true`、X と LinkedIn）で、送信から7日以上たち、まだ `metrics.csv` にない投稿を1行ずつ追記する（recorded_date＝今日、days_after＝経過日数、format・kind・source は history.csv かタグから。LinkedIn は reposts・clicks が無ければ空欄）。massa が手で投稿したもの（via: network）は記録しない。
9. **履歴を記録**：`history.csv` に1行追記（date, format, article_url, article_title, quote, buffer_post_id, note, kind, source, channels）して、`metrics.csv`・`site_items.csv` の変更とあわせて commit・push。`buffer_post_id` は X の ID。LinkedIn の ID は note 欄に `LinkedIn:<ID>` と書く（紹介回数を二重に数えないよう、行は1日1行のまま）。LinkedIn がサイトの項目の日は note 欄に `LinkedIn(サイト):<ID> <媒体名>` と書く。kind は 初回／再紹介、source は X の素材（note）、channels は `X` か `X+LinkedIn`。
10. **承認依頼**：最後のメッセージで、massa に承認を依頼する。
   - 冒頭に「今日（M/D）12:15予定｜<形式>」と、LinkedIn を作った日は「＋LinkedIn」（サイトの項目なら「＋LinkedIn（サイト）」）
   - 各投稿の本文を全文そのまま見せる（X：thread なら1投稿目・2投稿目を分けて。続けて LinkedIn）
   - thread の日は引用カード画像を SendUserFile で添付して見せる
   - LinkedIn を作らなかった日は、その理由を一行（例：今週2本済み／新着なし）
   - 「このままで良ければOK、直したいところがあれば修正内容を教えてください」で締める（LinkedIn がある日は、X だけ・LinkedIn だけの OK もありうると添える）

## 承認を受けたとき（同じセッションで massa が返信してきた場合）

- OK は投稿ごとに扱う。「OK」だけならその日の下書きすべて、「X はOK」なら X だけを予約し、もう一方は下書きのまま返事を待つ。
- **OK（🙆‍♀️ や「いいよ」なども含む明確な了承）**：`edit_post` でその下書きを `mode: customScheduled`、`dueAt: <当日>T12:15:00+09:00`、`saveToDraft: false` にして予約する。`create_post` に draftId を渡す方法は下書きが重複して残るので使わない。予約後に `list_posts` で予約済みになったこと・下書きが残っていないことを確認し、「12:15に予約しました」と一言返す。
- **修正の指示**：`edit_post` で本文（thread なら outer text と `metadata.twitter.thread` の全投稿）を直し、直した全文を見せてもう一度 OK をもらう。引用カードの文を変える場合は画像を作り直し、新しいコミットIDのURLで差し替える。
- **12:15 を過ぎてから OK が来た**：その日の投稿は見送るか、すぐ後の時刻にするかを massa に聞く（勝手に即時投稿しない）。
- **返信がない**：何もしない。下書きは Buffer に残るだけで投稿されない。
- 承認はその日のその投稿だけに有効。過去の OK を別の日の投稿に流用しない。
- 運用ルールそのものへの指示（頻度・形式など）は、承認とは別に扱う。この RUNBOOK と予約タスクを直し、commit・push する。

## 失敗時

- 画像の生成・push・URL確認のどれかに失敗した → その日は `link` 形式で下書きを作り、`history.csv` の note 欄に理由を書く。報告でも一言伝える。
- LinkedIn だけ失敗した（チャンネルが切れている等） → X は通常どおり進め、報告で LinkedIn が作れなかったことと理由を伝える。
- Buffer の呼び出しが失敗した → 1回だけ再試行。それでも駄目なら、作った投稿文を報告に載せて終了（massa が手で入れられるように）。
- RSS や記事本文が取れない → 1回再試行。駄目なら履歴にある過去の記事と引用を使い回さず、報告で状況を伝えて終了。
- 会社サイトが読めない → LinkedIn の (a) を飛ばし、報告で一言伝える（X はそのまま進める）。

## 判断材料（2026-12-03 massa 了承）

ねらい：1投稿の表示が数十回の規模では、日々の差は記事や曜日の違いで簡単にひっくり返る。条件を記録して、4週間ごとに1つの条件だけを比べる。

- **記録**：投稿ごとのタグ（手順7）と、送信7日後の成績（手順8、`metrics.csv`）。
- **いちばん大事な指標は note 側**：X のクリックはほぼ0。note のダッシュボードの「記事の流入元」（X・LinkedIn・Facebook など）と記事ごとのページビューが、実際に読まれたかを示す。毎月最初の平日の承認依頼の末尾で、massa に「note のダッシュボード（過去28日、アクセス状況と記事の流入元）のスクリーンショット」を一行で頼み、もらったら `note_stats.csv` に1行足す。基準値は 2026-12-03 の行（過去28日：PV 485、X 経由 4PV、LinkedIn 経由 38PV、Facebook 経由 84PV）。
- **比べる順番**（1区切り4週間。結果は massa が決める）：
  1. X の `link` と `thread`（2026-11-26〜12-23）。2026-12-24 以降最初の実行で、表示回数・エンゲージメント率・クリックの**中央値**を形式ごとに比べ、報告の末尾に短く添える。中央値に1.3倍以上の差があれば多い方に寄せることを提案し、なければ「差なし」と書く。LinkedIn も同じように比べるが、本数が少ないので参考扱い。
  2. 初回と再紹介（次の4週間）。
  3. 時事フック（2027-01-05 開始。下の節）。
- **途中経過**：2026-12-10 以降は、毎週月曜の実行で、それまでの中央値を形式ごとに1〜2行だけ報告の末尾に添える（判定はしない）。
- 形式の切り替えは massa が決める。決まるまでは日替わりを続ける。

## 時事フック（2027-01-05 開始。2026-12-03 massa 決定）

- News Brief（Dropbox `/Work - Telos Eros Ethos/8_Claude/News Brief/`）の前日夕〜当日朝の回から、note の論考とつながる話題を1つ選び、「ニュースの事実1〜2文 → 論考の視点 → 問い → note のリンク」で X を書く。
- 事実の裏どりは massa がする。Claude は承認依頼で、使った事実ごとに「どの News Brief の回か・元の媒体と日付」を添え、裏どりしやすくする。企業名や係争中の当事者を責める書き方はしない。
- 頻度と、link／thread との入れ替え方は、比較1（link と thread）の結果を massa に報告するとき（12/24以降最初の実行）に、案を添えて決めてもらう。決まるまでは始めない。タグは開始時に `形式:時事` を作る。
