# 07. マニフェストの仕様

マニフェストは、ツール 1 種類について「どこから入手し、どう展開し、どの実行ファイルを使い、どの環境変数を設定するか」を書いた TOML ファイルです。ツールごとの違いは、できる限りマニフェストで表現します。マニフェストで書けない処理だけを、本体の Go コード（内蔵処理）として実装します。

## 1. 方針

- **宣言だけを書きます。** 条件分岐や繰り返しを書く仕組みはありません。OS による違いは `[platforms]` で、バージョンによる違いは `[[overrides]]` で表します。
- **項目は、この資料に書いたものだけです。** 未知の項目があるマニフェストは、読み込み時にエラーにします。書き間違いを早く見つけるためです。
- **スクリプト言語は内蔵しません。** マニフェストから、プログラムを実行することもできません。インストールの途中でプログラムを実行するのは、内蔵処理だけです（6 節）。
- **同梱のマニフェストが使わない項目は、設けません。** 使わない処理は、試験されないまま残るためです（[11-decisions.md](11-decisions.md) の DEC-59、DEC-62、DEC-65）。例外は、試験用のマニフェストで使う `[versions]` の `static` だけです（4.4 節）。
- **項目の読み込みと検証（7 節）は、フェーズ 1 で全項目を実装します。** 各項目の動作を実装するフェーズと、フェーズの途中での扱い（動作をまだ実装していない項目と方式）は、[10-roadmap.md](10-roadmap.md) の 5 節の「マニフェストの項目を実装するフェーズ」に定めます。この資料の例は、すべてのフェーズを終えたときの形です。
- **項目や内蔵処理を増やすときは、[10-roadmap.md](10-roadmap.md) の 3 節の手順で決定を記録します。**

## 2. 置き場所と読み込み

| 種類 | 場所 | 説明 |
|---|---|---|
| 同梱 | リポジトリの `manifests/<名前>.toml` | ビルド時に本体へ埋め込みます。本体の更新とともに新しくなります。 |
| 利用者 | `<ルート>/config/manifests/<名前>.toml` | 利用者が置きます。ツールの追加と、同梱の定義の上書きができます。 |

- ファイル名は、`name` の値に `.toml` を付けたものでなければなりません。
- 同じ `name` のマニフェストが両方にある場合、利用者のものだけを使います。項目単位で混ぜ合わせることはしません。
- 外部からマニフェストを取得する機能はありません。
- 利用者のマニフェストに誤りがある場合、そのツールだけが使えなくなります。他のツールには影響しません。同梱に同じ `name` のマニフェストがあっても、それには切り替えません。誤りの内容は `anyver doctor` と、そのツールを指定したコマンドが表示します。

## 3. 全体の形

Node.js を例に、全体の形を示します。同梱の `node` のマニフェストの全文です。ただし、インストール先に書くスクリプト（`anyver-npm-guard.cjs`）の中身だけは省いています。中身は [08-tools.md](08-tools.md) の `node` にあります。各部分の定義は、コメントに示した節にあります。`[options]`、`[[overrides]]`、`[notes]` を使う例は、8 節にあります。

```toml
# 基本項目（4.1 節）
schema = 1
name = "node"
display_name = "Node.js"
description = "JavaScript runtime"
homepage = "https://nodejs.org/"
aliases = ["nodejs"]
default_version = "26"      # バージョンを省略したときに使う系列（LTS。公開のたびに見直す）

# 対応する OS・CPU と、その場合に使う値（4.2 節）
[platforms.windows-x64]
vars = { os = "win", arch = "x64", ext = "zip", file = "win-x64-zip" }

[platforms.windows-x64.bins]
dirs = ["."]
shared_dirs = ["{data_dir}/npm"]
exclude = ["install_tools", "nodevars"]     # 配布物に含まれる補助のバッチファイル

[platforms.windows-x64.bins.launch]
npm = ["{install_dir}/node.exe", "--require", "{install_dir}/anyver-npm-guard.cjs", "{install_dir}/node_modules/npm/bin/npm-cli.js"]
npx = ["{install_dir}/node.exe", "{install_dir}/node_modules/npm/bin/npx-cli.js"]

[platforms.linux-x64]
vars = { os = "linux", arch = "x64", ext = "tar.gz", file = "linux-x64" }

[platforms.linux-x64.bins]
dirs = ["bin"]
shared_dirs = ["{data_dir}/npm/bin"]

[platforms.linux-x64.bins.launch]
npm = ["{install_dir}/bin/node", "--require", "{install_dir}/anyver-npm-guard.cjs", "{install_dir}/lib/node_modules/npm/bin/npm-cli.js"]
npx = ["{install_dir}/bin/node", "{install_dir}/lib/node_modules/npm/bin/npx-cli.js"]

# インストールできるバージョンの調べ方（4.4 節）
[versions]
type = "json"
url = "https://nodejs.org/dist/index.json"
list = "@this"
version = "version"
pattern = '^v(?P<version>\d+\.\d+\.\d+)$'
where = 'files.#(=="{file}")'

# 入手と展開（4.5 節）
[install]
type = "archive"
url = "https://nodejs.org/dist/v{version}/node-v{version}-{os}-{arch}.{ext}"
strip_components = 1

[install.checksum]
algorithm = "sha256"
source = "url"
url = "https://nodejs.org/dist/v{version}/SHASUMS256.txt"
format = "sums"

# npm の起動時に読み込ませるスクリプトを、インストール先に置く。
# 「npm install -g npm」が、この Node.js に同梱の npm を更新するようにする（08-tools.md の node の節）
[[install.post]]
write.path = "anyver-npm-guard.cjs"
write.content = '''
（中身は 08-tools.md の node の節に示す。ここでは省く）
'''

# 配布物に同梱の、npm と npx の起動用のファイルを削除する（Windows の配布物にだけある）。
# anyver は使わない。残すと、npm 自体の更新が「ファイルが既にある」というエラーで失敗する
[[install.post]]
delete = ["npm", "npm.cmd", "npm.ps1", "npx", "npx.cmd", "npx.ps1"]

# 実行ファイル（4.6 節。フォルダーは OS ごとに違うので、[platforms] に書いている）
[bins]
auto_reshim = true

# 起動時に設定する環境変数（4.7 節）
[env]
npm_config_prefix = "{data_dir}/npm"
npm_config_cache = "{cache_dir}"
COREPACK_HOME = "{cache_dir}/corepack"   # corepack がダウンロードしたものの置き場
YARN_GLOBAL_FOLDER = "{data_dir}/yarn"   # yarn 2 以降の共有のキャッシュと、yarn 1.x のグローバルのパッケージの置き場
```

## 4. 項目の定義

### 4.1 基本項目

| 項目 | 必須 | 説明 |
|---|---|---|
| `schema` | ○ | 書式の版。`1` を指定します。 |
| `name` | ○ | ツール名。コマンドの引数と `.anyver` で使う名前です。 |
| `display_name` | ○ | 表示用の名前。 |
| `description` | ○ | 1 行の説明（英語）。 |
| `homepage` | | 公式サイトの URL。 |
| `aliases` | | コマンドの引数で受け付ける別名の配列。 |
| `default_version` | | バージョンを省略したときに使う指定です（おすすめのバージョン）。前方一致の形（`"26"`、`"3.14"` など）、または `latest` を書きます。省略時は `latest` です。 |
| `requires` | | このツールが動くために必要な、他のツールの `name` の配列（例: Android SDK に対する `["java"]`）。 |
| `plain_path` | | `true` にすると、「インストール先のパスに空白または非 ASCII 文字があると動かないツール」であることを示します。既定は `false`。 |

`name` と `aliases`:

- `name` は、英小文字で始まり、英小文字、数字、ハイフンだけを使います。
- `downloads`、`versions`、`anyver`、`anyver-shim` は、`name` に使えません。`downloads` と `versions` は、ツールのキャッシュ（`cache/<ツール>`）が、anyver のキャッシュ（`cache/downloads`、`cache/versions`）と同じフォルダーになるためです。`anyver` と `anyver-shim` は、anyver 自身の実行ファイルの名前とまぎらわしいためです。
- `aliases` の各要素は、`name` と同じ文字の規則に従います。
- ツール名の指定は、まず `name`、次に `aliases` の順に探します。ほかのマニフェストの `name` と同じ別名は、使われません。同じ別名を複数のマニフェストが持つ場合は、`name` の辞書順で先のツールを指します。別名の重なりは、検証のエラーにしません（7 節）。

`default_version`:

- 長期サポートの系列があるツール（Node.js、Java、.NET）や、公開された直後の系列では周辺のパッケージがそろっていないことがあるツール（Python）で、初めて使う人に向く系列を指定します。
- この値からバージョンを確定する規則は、[04-cli.md](04-cli.md) の `anyver use` の手順 1 と、`anyver install` に定義します。一致するバージョンがない場合の扱いも、そこに定義します。コマンド別の規則の表は、同資料の「ツール名とバージョンの指定」にあります。
- 同梱のマニフェストの値は、anyver を公開するたびに見直します（方針は [08-tools.md](08-tools.md) の各ツールの節）。

`requires`:

- `anyver doctor` が、不足を知らせるために使います（[06-shell-integration.md](06-shell-integration.md) の D-21）。
- 自動でインストールすることはしません。shim が、必要なツールの環境変数を設定することもしません。
- 書いた名前のマニフェストがあるかどうかは、検証では調べません（7 節）。

`plain_path`:

- ルートのパスに空白または非 ASCII 文字がある場合、`anyver install` が注意を表示してから続けます。`anyver doctor` の D-01 も、該当するインストール済みのツールとして名前を表示します。
- 配布元が制限を明記しているツールにだけ指定します（[13-tool-setup.md](13-tool-setup.md) の 3.1 節）。

### 4.2 `[platforms.<識別子>]`

対応する OS・CPU ごとに 1 つ書きます。**この表があることが、その OS・CPU に対応していることを意味します。**

識別子は `windows-x64`、`windows-arm64`、`linux-x64`、`linux-arm64` のいずれかです。

| 項目 | 説明 |
|---|---|
| `vars` | 置換に使う値の表。名前は英小文字、数字、下線で、値は文字列です。URL に埋め込む OS 名や拡張子など、OS・CPU によって変わる文字列を定義します。 |
| `versions`、`install`、`bins`、`env`、`notes` | 同名の項目（4.4〜4.7、4.9）を、この OS・CPU に限って上書きします。 |

- `vars` に定義した名前は、置換として使えます（5 節）。
- 現在の OS・CPU の表がないマニフェストは、エラーではありません。そのツールは、その OS・CPU では「未対応」として扱います（[04-cli.md](04-cli.md) の「ツール名とバージョンの指定」と `anyver current`）。

### 4.3 `[options.<名前>]`

利用者が `config.toml` の `[tools.<ツール>.options]` で切り替えられる選択肢を定義します（[04-cli.md](04-cli.md) の 7 節）。

| 項目 | 必須 | 説明 |
|---|---|---|
| `default` | ○ | 既定値（文字列）。`vars` の値を置換として使えます。 |
| `description` | ○ | 説明（英語）。 |

値は `{opt.<名前>}` で参照します。

- 名前は、英小文字、数字、下線で書きます（`vars` と同じ規則です）。
- 値は文字列です。選べる値を限定する項目はありません。値が正しいかどうかは、値を使う側（内蔵処理など）が、インストールのときに検査します。
- 選択肢の値は、インストールのときに確定し、インストール記録に保存します（[03-architecture.md](03-architecture.md) の 7.1 節）。
- `[options]` は、`[platforms]` と `[[overrides]]` では上書きできません。OS による既定値の違いは、`vars` で表します（8 節の Rust の例）。

### 4.4 `[versions]`

インストールできるバージョンの一覧を得る方法です。`type` で方式を選びます。

| `type` | 方式 |
|---|---|
| `json` | JSON を取得し、指定した場所からバージョンを取り出します。 |
| `git-tags` | Git リポジトリのタグ一覧を取得します。 |
| `text` | テキストを取得し、正規表現に一致する部分を取り出します。 |
| `static` | マニフェストに書いた一覧を使います。 |
| `builtin` | 内蔵処理を呼びます。 |

共通の規則:

- `pattern` は正規表現です（Go の正規表現。後方参照と先読みは使えません）。`json`、`git-tags`、`text` で使います。`version` という名前のグループが必須で、その部分がバージョンになります。一致しないものは一覧から除きます。ベータ版やリリース候補を除く役割も、この正規表現が担います。
- `pattern` の他の名前付きグループは、そのバージョンに限って使える置換になります（例: `(?P<rev>\d+)` は `{rev}`）。
- 名前付きグループは、`version` グループの中に入れ子にして書けます。全体をバージョンにして、その一部を別の置換として取り出す場合に使います。たとえば `'^(?P<version>(?P<base>\d+\.\d+\.\d+)-r(?P<rev>\d+))$'` は、`1.2.3-r4` の全体を `{version}`、`1.2.3` を `{base}`、`4` を `{rev}` にします（実際の例は [08-tools.md](08-tools.md) の `winlibs`）。
- `pattern` には置換を適用しません。正規表現の中の `{` と `}`（`\d{8}` など）は、そのまま正規表現として扱います。
- `min_version` を書くと、それより古いバージョンを一覧から除きます。どの `type` でも使えます。配布物の形が古いバージョンで異なり、対応しない場合に使います。
- 同じバージョンが複数回現れた場合は、最初のものを使います。
- 得られた一覧は、[04-cli.md](04-cli.md) の比較規則で並べ替えます。
- 現在の OS・CPU 向けの配布物がないバージョンは、できる限り一覧から除きます（`json` の `where` など）。
- 一覧は、バージョンごとの「置換として使える値」と一緒に、キャッシュに保存します（[03-architecture.md](03-architecture.md) の 7.5 節）。値とは、`pattern` の名前付きグループ、`{tag}`、`fields`、内蔵処理が返した値です。インストールは、保存した値で `[install]` の置換を展開します。
- キャッシュには、取得に使ったマニフェストの内容のハッシュ（`manifest_sha256`）と、選択肢の値（`options`）も保存します。どちらかが現在のものと違う場合は、キャッシュを使わず、一覧を取り直します。マニフェストや選択肢を変えた後に、古い定義で取り出した値が使われないようにするためです。有効期間など、ほかの条件は、[03-architecture.md](03-architecture.md) の 7.5 節に定義します。

#### `type = "json"`

| 項目 | 必須 | 説明 |
|---|---|---|
| `url` | ○ | JSON の URL。 |
| `list` | ○ | 要素の配列を指すパス。ルートが配列なら `@this`。 |
| `version` | ○ | 各要素の中で、バージョンの文字列を指すパス。要素自体が文字列なら `@this`。 |
| `pattern` | ○ | 上記の共通規則。 |
| `where` | | 各要素に対して評価するパス。結果が存在し、偽や空でない要素だけを採用します。 |
| `fields` | | 名前とパスの表。各要素から取り出した値が、置換 `{名前}` になります（チェックサムやファイル名の取得に使います）。 |
| `next` | | 続きの JSON の URL を指すパス（ルートから）。あれば続けて取得します。最大 10 回です。値が相対 URL の場合は、その JSON を取得した URL を基準にして、絶対 URL に直します。 |

パスは gjson の書式です。`where` と `fields` のパスには置換を書けます。置換は、要素ごとに、その要素のバージョンを使って展開してから評価します。`list`、`version`、`next` には、置換を適用しません（5.2 節）。

#### `type = "git-tags"`

| 項目 | 必須 | 説明 |
|---|---|---|
| `repo` | ○ | Git リポジトリの URL（`https://`）。 |
| `pattern` | ○ | タグ名に対する正規表現。 |

- タグ名そのものは `{tag}` で参照できます。
- 本体は、Git の HTTP プロトコルでタグ一覧を直接取得します（`<repo>/info/refs?service=git-upload-pack` の応答を読みます）。git コマンドは不要です。GitHub の API を使わないので、API の回数制限を受けません。

#### `type = "text"`

| 項目 | 必須 | 説明 |
|---|---|---|
| `url` | ○ | テキストの URL。 |
| `pattern` | ○ | 全文から一致する部分をすべて探します。重複は 1 つにまとめます。 |

#### `type = "static"`

| 項目 | 必須 | 説明 |
|---|---|---|
| `list` | ○ | バージョンの文字列の配列。 |

ネットワークを使わない試験用のマニフェストで使います。同梱のマニフェストは使いません（[11-decisions.md](11-decisions.md) の DEC-65）。`pattern` は書きません。

#### `type = "builtin"`

| 項目 | 必須 | 説明 |
|---|---|---|
| `handler` | ○ | 内蔵処理の名前（6 節）。 |
| `params` | | 内蔵処理に渡す値の表。名前と文字列の組です。受け取る名前は、内蔵処理ごとに決まっています（6 節）。 |

### 4.5 `[install]`

入手と展開の方法です。`type` で方式を選びます。

| `type` | 方式 |
|---|---|
| `archive` | 圧縮ファイルをダウンロードし、検証して、インストール先に展開します。 |
| `builtin` | 内蔵処理を呼びます。 |

`archive` が扱う形式は、zip、tar.gz、tar.xz の 3 つです。圧縮されていない実行ファイル 1 つだけの配布物を置く方式と、7z 形式と tar.zst 形式の展開は、設けません。同梱するツールに、それらを使うものがないためです（[11-decisions.md](11-decisions.md) の DEC-59、DEC-62）。

インストールの流れ（ダウンロード、検証、展開、排他ロックの範囲、失敗したときの扱い）は、`archive` については [03-architecture.md](03-architecture.md) の 5 節に、`builtin` については 6.3 節に定義します。

#### `type = "archive"`

| 項目 | 必須 | 説明 |
|---|---|---|
| `url` | ○ | ダウンロードする URL。 |
| `format` | | `zip`、`tar.gz`、`tar.xz` のいずれか。省略時は URL の末尾から判定します。 |
| `strip_components` | | 展開するときに取り除く先頭フォルダーの数。既定は 0。 |
| `checksum` | | 検証の方法（下記）。 |
| `post` | | 展開後の手順の配列（下記）。 |

- `format` を省略した場合は、置換を展開した URL の末尾で判定します。`?` 以降を除いた部分が、`.zip`、`.tar.gz`、`.tar.xz` のどれで終わるかを見ます。どれでもなければ、インストールをエラーにします。

#### `type = "builtin"`

| 項目 | 必須 | 説明 |
|---|---|---|
| `handler` | ○ | 内蔵処理の名前（6 節）。 |
| `params` | | 内蔵処理に渡す値の表。名前と文字列の組です。受け取る名前は、内蔵処理ごとに決まっています（6 節）。 |

`type = "builtin"` の `[install]` に書けるのは、この 2 つだけです。`url`、`checksum`、`post` などを書くと、検証でエラーにします。必要なダウンロードと検証は、内蔵処理が自分で行います（6 節）。

#### `[install.checksum]`

| 項目 | 必須 | 説明 |
|---|---|---|
| `algorithm` | ○ | `sha256`、`sha512`、`sha1` のいずれか。 |
| `source` | ○ | `value`、`url`、`github` のいずれか。 |
| `value` | `source = "value"` のとき | 16 進文字列。通常は `[versions.fields]` で取り出した値を `{sha256}` のように参照します。 |
| `url` | `source = "url"` のとき | チェックサムが書かれたファイルの URL。 |
| `format` | `source = "url"` のとき | `raw` または `sums`（下の表）。 |
| `repo`、`tag`、`asset` | `source = "github"` のとき | GitHub のリリースについて、API が返すアセットのダイジェストを使います。配布元がチェックサムのファイルを提供していない場合に使います。`repo` は `所有者/名前` の形です。 |

`format` で選ぶ、チェックサムのファイルの形式は、次の 2 つです。

| `format` | ファイルの形 | 使う値 |
|---|---|---|
| `raw` | 先頭に 16 進文字列がある。 | ファイルの最初の語（空白または改行の前まで）。 |
| `sums` | `<16 進文字列> <ファイル名>` の行が並ぶ。 | ファイル名が、ダウンロードするファイル名と一致する行の 16 進文字列。 |

`sums` の行は、次の規則で読みます。

- 16 進文字列とファイル名の間は、1 つ以上の空白またはタブです。
- ファイル名の先頭の `*`（バイナリの印）は、無視します。ファイル名にフォルダーが付いている場合（`./x.zip`、`dir/x.zip`）は、最後の `/` より後ろを使います。
- 比べる相手は、ダウンロードする URL（置換を展開した後）の、最後の `/` より後ろの部分です。`?` 以降を除き、パーセントエンコードを元の文字に戻してから比べます（`%2B` は `+`）。大文字と小文字は区別します。
- 一致する行が複数ある場合は、最初の行を使います。空行と、形の合わない行は、飛ばします。
- 一致する行がない場合は、検証の失敗として扱います。

`source = "github"` は、次のように取得します。

- `<API の基点>/repos/<repo>/releases/tags/<tag>` を取得します。API の基点は、`https://api.github.com` です（テストでの差し替えは 6.1 節）。
- 応答の `assets` のうち、`name` が `asset` と一致する要素の `digest` を使います。`digest` は、`<アルゴリズム>:<16 進文字列>` の形です（例: `sha256:9f2c…`）。`:` より後ろを、16 進文字列として比べます。
- `:` より前が `algorithm` と違う場合と、`name` が一致するアセットがない場合は、検証の失敗として扱います。
- 一致するアセットに `digest` がない場合（項目がない、または値が空）は、`checksum` を書かない場合と同じに扱います。「検証情報がありません」という注意を表示して、インストールを続けます。古いリリースのアセットには、ダイジェストがないことがあるためです。
- API の応答の項目名と値の形、古いリリースのアセットにダイジェストがあるかどうかは、要検証（V-55）です。

どの `source` でも、次の規則に従います。

- 16 進文字列は、大文字と小文字を区別せずに比べます。
- 16 進文字列の長さが `algorithm` と合わない場合は、検証の失敗として扱います（`sha256` は 64 文字、`sha512` は 128 文字、`sha1` は 40 文字）。
- チェックサムのファイルでは、行末の復帰（CR）と、先頭の BOM を無視します。
- 検証に失敗した場合は、インストールを中止します（[03-architecture.md](03-architecture.md) の 11 節の終了コード 6）。
- チェックサムのファイルの取得と、GitHub の API の呼び出しは、ダウンロードと同じ扱いです。失敗した場合は、ダウンロードの失敗です（やり直しの規則は [03-architecture.md](03-architecture.md) の 5 節）。

`checksum` を書かないツールは、インストール時に「検証情報がありません」という注意を表示します。同梱のマニフェストでは、配布元が何も提供していない場合に限って省略します。

#### `[[install.post]]`

展開後の手順です。展開の後、インストール先のフォルダーが最終的な場所に置かれてから、上から順に実行します。1 つの手順には、次の 4 つのキーのうち 1 つだけを書きます。

| キー | 値 | 働き |
|---|---|---|
| `move` | `{ from = "...", to = "..." }` | ファイルまたはフォルダーを移動します。 |
| `delete` | 文字列の配列 | ファイルまたはフォルダーを削除します。存在しないものは、飛ばします。 |
| `mkdir` | 文字列の配列 | フォルダーを作ります。 |
| `write` | `{ path = "...", content = "..." }` | テキストファイルを書きます。同じ名前のファイルがあれば、置き換えます。 |

パスは、インストール先からの相対パスで、区切りは `/` です。インストール先の外を指すパス（絶対パス、`..` を含むパス）は、検証でエラーにします。`*` などのワイルドカードは使えません。

- **プログラムを実行する手順はありません。** インストールの途中でプログラムを実行する必要があるツールは、内蔵処理で扱います（6 節）。
- `move` は、名前の変更で行います。`from` が存在しない場合と、`to` が既に存在する場合は、エラーにします。`to` の親フォルダーがなければ、作ります。
- `delete` は、フォルダーを中身ごと削除します。
- `mkdir` は、途中のフォルダーも作ります。既にフォルダーがあれば、何もしません。
- `write` は、親フォルダーがなければ作ります。ファイルの文字コードは、UTF-8（BOM なし）です。
- `write` の `content` には、置換を適用しません。設定ファイルやスクリプトの `{` と `}` を、そのまま書けるようにするためです。書いた内容が、そのままファイルになります（改行は LF）。
- 内容が長い場合は、`write.path` と `write.content` に分けて、複数行の文字列（`'''`）で書けます（3 節の例）。
- `write` は、ツールが自分で読むファイル（設定ファイル、起動時に読み込むスクリプト）を置くためのものです。anyver が、書いたファイルを実行することはありません。
- 手順が 1 つでも失敗した場合は、インストールを失敗とします（その後の片付けは [03-architecture.md](03-architecture.md) の 5 節）。

### 4.6 `[bins]`

shim にする実行ファイルの場所です。

| 項目 | 必須 | 説明 |
|---|---|---|
| `dirs` | ○ | 実行ファイルのあるフォルダーの配列。インストール先からの相対パスです。インストール先そのものは `"."` と書きます。 |
| `shared_dirs` | | そのツールの全バージョンで共有する、実行ファイルのフォルダーの配列（共有フォルダー）。ツールが、インストールの後でコマンドを入れる場所を指定します（例: `{data_dir}/gopath/bin`）。 |
| `launch` | | コマンド名から配列への表。そのコマンドを、フォルダーの中の同名の実行ファイルではなく、配列の先頭の実行ファイルに、2 番目以降を引数として前に付けて起動します（`launch` のコマンド）。 |
| `exclude` | | shim にしないコマンド名の配列。`*` を使えます。 |
| `auto_reshim` | | `true` にすると、実行のたびにフォルダーの更新を確認し、実行ファイルの増減を shim に反映します。パッケージを追加できるツール（Node.js、Python、Go、Rust など）で指定します。既定は `false`。 |
| `console_utf8` | | コマンド名の配列。`*` を使えます。Windows で、ここに一致するコマンドを shim が起動するとき、コンソールの出力コードページを、実行中だけ 65001（UTF-8）にします。既定は空の配列です。 |

`dirs` と `shared_dirs`:

- 内蔵処理がインストール先に実行ファイルを置かない場合は、`dirs` を空の配列にします。
- `shared_dirs` には、`npm install -g` や `go install` で入るコマンドの置き場のように、ツールが決める場所を書きます。使える置換は、`{data_dir}`、`{cache_dir}`、`{root}`、`{exe}`、`[platforms.*.vars]` の名前だけです。バージョンや選択肢によって変わる値は使えません。
- `dirs` のコマンドは、そのバージョンを選んでいるときだけ使えます。`shared_dirs` のコマンドは、そのツールのどのバージョンを選んでいても使えます。
- 調べ方、コマンド名が重なったときの扱い、索引の作り方は、[05-shim.md](05-shim.md) の 10 節に定義します。

`launch`:

- バッチファイルを介さずに起動したい場合（`npm`）、実行ファイルがないコマンドを用意したい場合（`pip`）、決まった引数を常に付けたい場合（`java`）に使います。
- 配列の先頭は、`{install_dir}` で始まるフルパスで書きます。**Windows 向けの定義では、`.exe` または `.com` のファイルに限ります。** バッチファイル（`.cmd`、`.bat`）は書けません。shim は、`launch` のコマンドを、cmd を介さない方法で起動するためです（[05-shim.md](05-shim.md) の 6.1 節）。Linux 向けの定義では、実行権限のあるファイルを書きます。
- 2 番目以降には、実行ファイル自身へのオプションも書けます（`node` の `--require` など）。パスを書く場合は、`{install_dir}` などを使ったフルパスで書きます。
- 配列が 1 要素だけの場合は、別名になります（8 節の Python の例の `python3`）。
- コマンド名（表のキー）は、拡張子を付けずに書きます。Windows 向けの定義では、英小文字で書きます。
- `launch` に書いたコマンドは、`dirs` に同名の実行ファイルがあっても、`launch` のほうを使います。`exclude` の対象にはなりません。

`exclude` と `console_utf8` の書き方:

- 比べる相手は、コマンド名です。Windows では、拡張子を除いて小文字にした名前です。Windows 向けの定義では、英小文字で書きます。
- `*` は、0 文字以上の任意の文字列に一致します。ほかの文字は、その文字そのものに一致します。
- `exclude` は、`dirs` と `shared_dirs` で見つかったコマンドに適用します。

`auto_reshim`:

- 確認の方法と、作り直しを依頼する条件は、[05-shim.md](05-shim.md) の 8 節に定義します。

`console_utf8`:

- UTF-8 のバイト列を、そのままコンソールへ書くコマンドに指定します。同梱のマニフェストでは、`ninja`、`winlibs` と `winlibs-llvm` の GCC のコマンド、JDK 19 以降の `java` のコマンドです。指定するツールと理由は、[13-tool-setup.md](13-tool-setup.md) の 3.5 節に示します。
- 切り替えの手順は、[05-shim.md](05-shim.md) の 6.4 節に定義します。Linux では無視します。
- そのバージョンの `dirs` と `launch` のコマンド名と照らし合わせて、一致した名前をインストール記録に書きます。共有フォルダーのコマンドは、対象になりません。
- 利用者は、`config.toml` の `[tools.<名前>]` の `console_utf8` で置き換えられます（[04-cli.md](04-cli.md) の 7 節）。空の配列にすると、そのツールでは切り替えを行いません。

### 4.7 `[env]`

ツールを起動するときに設定する環境変数です。名前と値の表で、値に置換を使えます。

- **値を空文字列にすると、その変数を子プロセスの環境から取り除きます。** 親プロセスから受け取った値が、別のインストール先を指してしまう変数に使います（例: `GOROOT = ""`。他の方法で入れた Go や IDE の拡張機能が設定した `GOROOT` が残っていると、anyver の Go が正しく動かなくなるためです）。
- ここに書いた変数は、親プロセスから同じ名前の変数を受け取っていても、常に上書きします。
- 変数の名前は、ツールが文書で示している綴りで書きます（npm は小文字の `npm_config_prefix`）。Linux では、大文字と小文字が違う名前は別の変数になるためです。
- PATH は書けません。書いた場合は、検証でエラーにします（名前は、大文字と小文字を区別せずに比べます）。
- 利用者は `config.toml` の `[tools.<名前>.env]` で、変数ごとに上書きまたは追加できます。そこでも、同じ置換を使えます。

同梱のマニフェストに書く変数は、次の 3 種類です。新しいツールのマニフェストを書くときも、これに従います。

| 種類 | 例 |
|---|---|
| ツールが動くために必要な変数 | `JAVA_HOME`、`DOTNET_ROOT`、`ANDROID_HOME`、`LIBCLANG_PATH` |
| データとキャッシュの置き場を、ルート内に向ける変数 | `GOPATH`、`npm_config_prefix`、`CARGO_HOME`、`PIP_CACHE_DIR` |
| anyver の管理と食い違う動作を止める変数 | `GOTOOLCHAIN=local`、`RUSTUP_TOOLCHAIN`、`DOTNET_MULTILEVEL_LOOKUP=0`、`DOTNET_ADD_GLOBAL_TOOLS_TO_PATH=0`、`PNPM_CONFIG_UPDATE_NOTIFIER=false` |

- 3 つ目の「anyver の管理」とは、anyver が選んだバージョンが動くことと、ルートの外を変更しないことです。ツールの更新の通知は、案内されるコマンドが anyver の下で使えず、変数で止められる場合に限って、止めます（`pnpm`。[08-tools.md](08-tools.md) の `pnpm`）。pnpm が、プロジェクトの `packageManager` に書かれた版へ自分で切り替える動作は、例外として、止めません（DEC-73）。
- ツールのデータの置き場を向ける変数は、そのツールを起動するマニフェストに書きます。pnpm の変数は、`pnpm` のマニフェストに書き、`node` のマニフェストには書きません。ほかの方法で入れた pnpm が、`node` の下で動くときに、置き場が変わらないようにするためです（[12-ecosystem.md](12-ecosystem.md) の 3.8 節。DEC-72）。
- このほか、別のインストール先を指してしまう変数（`GOROOT`、`PYTHONHOME` など）を、空の値で取り除きます。
- これ以外の、ツールの既定の動作を変える変数は、同梱のマニフェストには書きません。出力の文字コード、メッセージの言語、利用状況の送信、コンパイル結果の再利用など、利用者の好みで決まるものです。利用者が `config.toml` に書きます（[13-tool-setup.md](13-tool-setup.md) の 6 節に例があります）。
- **例外は 1 つで、Windows で、パイプへの出力を UTF-8 にそろえるための指定です。** `python` の `PYTHONIOENCODING` が、これに当たります（[13-tool-setup.md](13-tool-setup.md) の 3.5 節、[11-decisions.md](11-decisions.md) の DEC-61）。

### 4.8 `[[overrides]]`

バージョンの範囲によって定義を変える場合に書きます。配布物のファイル名が途中で変わったツールなどで使います。

| 項目 | 必須 | 説明 |
|---|---|---|
| `versions` | ○ | 条件。比較演算子（`<`、`<=`、`>`、`>=`、`=`）とバージョンの組を、カンマで区切って並べます。すべてを満たすバージョンに適用します（例: `">=18.1.0, <19.0.0"`）。 |
| `platforms` | | 適用する OS・CPU の識別子の配列。省略時はすべてに適用します。 |
| `vars`、`install`、`bins`、`env` | | 上書きする内容。 |

- 条件の比較は、[04-cli.md](04-cli.md) の「ツール名とバージョンの指定」にある、新旧の比較の規則で行います。`=` は、文字列が完全に一致する場合です。
- `platforms` には、そのマニフェストが `[platforms]` で定義している識別子を書きます。
- `[versions]` の表、`[notes]` の表、`[options]` の表は、上書きできません。
- `[bins]` の `shared_dirs` も、上書きできません。共有フォルダーは、バージョンによらず同じ場所でなければならないためです。
- 合成の規則は、4.10 節に定義します。

### 4.9 `[notes]`

インストールを終えたときに、利用者に表示する案内です。そのツールを使うために PC 側で必要な準備や、見落としやすい設定を知らせます。

| 項目 | 必須 | 説明 |
|---|---|---|
| `en` | ○ | 英語の文。 |
| `ja` | | 日本語の文。省略した場合は、日本語の表示でも `en` を使います。 |

```toml
[platforms.linux-x64.notes]
en = "Linking needs a C compiler: sudo apt install build-essential"
ja = "リンクに C コンパイラーが必要です: sudo apt install build-essential"
```

複数行の文を書いた例は、8 節の Rust の例にあります。

- 表示するのは、`anyver install` と `anyver use` が、そのツールのバージョンを新しくインストールしたときです。インストール済みだった場合は表示しません。`-q` を付けた場合も表示しません。
- 表示先は標準エラー出力です。言語は、他のメッセージと同じ規則で決めます（[03-architecture.md](03-architecture.md) の 10 節の「言語」）。
- 置換は、`[env]` と同じものを使えます（`{install_dir}`、`{data_dir}` など）。
- OS によって内容が違う場合は、`[platforms.<識別子>.notes]` に書きます。基本の `[notes]` と両方がある場合は、`[platforms]` の側を使います。
- 案内を変えられるのは、OS・CPU ごとだけです。バージョン（`[[overrides]]`）や、選択肢（`[options]`）の値によって変えることはできません。
- 書くのは、1〜3 行の短い文です。詳しい説明は、説明書に載せます。同梱のマニフェストで案内を書くツールと、案内する内容の一覧は、[13-tool-setup.md](13-tool-setup.md) の 7.1 節に示します。文面は、[08-tools.md](08-tools.md) の各ツールの節と、8 節の Rust の例に示します。
- 内蔵処理は、自分が行ったことを知らせる文を、この案内の後に加えることができます（`rustup` が cargo の設定ファイルを作った場合など）。

### 4.10 定義を合成する順序

あるバージョンをインストールするときの定義は、次の順で合成します。

1. 基本の `[versions]`、`[install]`、`[bins]`、`[env]`、`[notes]`
2. 現在の OS・CPU の `[platforms.<識別子>]` に書かれた `vars`、`versions`、`install`、`bins`、`env`、`notes`
3. 条件を満たす `[[overrides]]` に書かれた `vars`、`install`、`bins`、`env`（ファイルに書かれた順。`[versions]` の表と `[notes]` の表は、上書きの対象外です）

合成は、項目ごとの置き換えです。

- `vars` と `env` は、名前ごとに置き換えます。
- それ以外は、表の直下のキーごとに置き換えます。配列と、表の中の表（`checksum`、`launch`、`fields` など）は、丸ごと置き換えます。
- `notes` は、表全体を置き換えます（`[platforms]` の側に `en` だけを書いた場合、基本の `ja` は使いません）。
- `versions` と `install` は、上書きする側の `type` が元と異なる場合、表全体を置き換えます（元のキーを残しません）。
- **必須の項目があるかどうかの検査は、合成した後の定義に対して行います。** 基本の表に必須の項目がなく、`[platforms]` の側だけに書いてあってもかまいません（`[bins]` の `dirs` を OS ごとに書く場合など）。
- 合成した定義の `[env]` と `console_utf8` には、最後に、`config.toml` の `[tools.<名前>]` の指定を重ねます。`env` は名前ごとに、`console_utf8` は丸ごと置き換えます（[04-cli.md](04-cli.md) の 7 節）。

## 5. 置換

文字列の中の `{名前}` は、値に置き換えられます。波かっこ自体を書きたい場合は `{{` と `}}` を使います。未定義の名前があるマニフェストは、エラーにします。置換を適用するのは、5.2 節の表に挙げた項目だけです。

### 5.1 置換の一覧

| 置換 | 値 | 種類 |
|---|---|---|
| `[platforms.*.vars]` の名前 | 定義した値。 | OS で決まる値 |
| `{exe}` | Windows では `.exe`、Linux では空。 | OS で決まる値 |
| `{opt.<名前>}` | 選択肢の値（4.3 節）。 | 選択肢 |
| `{version}` | バージョン（例: `22.11.0`）。 | バージョン |
| `pattern` の名前付きグループ | 一致した文字列。 | 一覧から得る値 |
| `{tag}` | Git のタグ名。`type = "git-tags"` の場合に使えます。内蔵処理 `pbs` も、同じ名前で値を返します。 | 一覧から得る値 |
| `[versions.fields]` の名前 | 取り出した値。 | 一覧から得る値 |
| 内蔵処理が返す置換 | 内蔵処理が返した値（6 節の表）。 | 一覧から得る値 |
| `{install_dir}` | インストール先（`<ルート>/installs/<ツール>/<バージョン>`）。 | フォルダー |
| `{data_dir}` | ツールの永続データ（`<ルート>/data/<ツール>`）。 | フォルダー |
| `{cache_dir}` | ツールのキャッシュ（`<ルート>/cache/<ツール>`）。 | フォルダー |
| `{root}` | ルート。 | フォルダー |

- 同じ名前を、2 か所で定義することはできません。対象は、`vars` の名前、`pattern` の名前付きグループ、`fields` の名前です。OS・CPU ごとに合成した定義（4.10 節）の中で調べます。
- 次の名前は、`vars` の名前、`fields` の名前、`pattern` の名前付きグループ（必須の `version` グループを除く）に使えません。`version`、`tag`、`exe`、`install_dir`、`data_dir`、`cache_dir`、`root` と、そのマニフェストが使う内蔵処理が返す名前です。

### 5.2 置換を適用する項目

「使える置換」は、5.1 節の表の「種類」で示します。

| 項目 | 使える置換 |
|---|---|
| `[platforms.*.vars]` の値 | すべて。ただし、その `vars` を参照する項目で使えない置換を含む場合は、その項目でエラーになります。 |
| `[options.*]` の `default` | OS で決まる値。 |
| `[versions]` の `url`、`repo`、`params` の値 | OS で決まる値、選択肢。 |
| `[versions]` の `where` と、`fields` のパス | OS で決まる値、選択肢、バージョン、`pattern` の名前付きグループ。 |
| `[install]` の `url`。`[install.checksum]` の `value`、`url`、`repo`、`tag`、`asset`。`[[install.post]]` のパス | OS で決まる値、選択肢、バージョン、一覧から得る値。 |
| `[install]` の `params` の値 | OS で決まる値、選択肢、バージョン、一覧から得る値、フォルダー。 |
| `[bins]` の `dirs` | OS で決まる値、選択肢、バージョン。 |
| `[bins]` の `shared_dirs` | OS で決まる値と、`{data_dir}`、`{cache_dir}`、`{root}`。 |
| `[bins.launch]` の配列の要素。`[env]` の値。`[notes]` の文。`config.toml` の `[tools.<名前>.env]` の値 | OS で決まる値、選択肢、バージョン、フォルダー。 |

- `[[install.post]]` のパスとは、`move` の `from` と `to`、`delete` と `mkdir` の各要素、`write` の `path` です。
- `[platforms]` と `[[overrides]]` の中に書いた同名の項目も、同じ扱いです。
- **これ以外の項目には、置換を適用しません。** `{` と `}` は、そのままの文字として扱います。主なものは、`pattern`、`[versions]` の `list`・`version`・`next`（gjson のパス）、`[[install.post]]` の `write` の `content`、基本項目（4.1 節）、`exclude`、`console_utf8` です。
- **一覧から得る値を使えるのは、`[install]` の中だけです**（`pattern` の名前付きグループは、`where` と `fields` のパスでも使えます）。`[bins]`、`[env]`、`[notes]` は、インストールの後で行う reshim でも展開し直します。そのときに確実に使えるのは、マニフェスト、バージョンの文字列、インストール記録の選択肢の値だけです。バージョン一覧のキャッシュは、残っているとは限りません。

### 5.3 展開の規則

- **`[platforms.*.vars]` の値の中でも、置換を使えます**（例: `asset = "tool-{version}-windows-x64.zip"`）。展開は、参照される側から順に行います。循環があればエラーにします。
- **URL の中に展開する値は、URL として安全な形に変換します。** 対象は、URL を書く項目です（`[versions]` の `url` と `repo`、`[install]` の `url`、`[install.checksum]` の `url`）。英数字と `-`、`.`、`_`、`~`、`/` 以外の文字を、パーセントエンコードします（`+` は `%2B` になります）。ただし、値が URL の形である場合（配布元の索引から取り出した URL をそのまま使う場合）は、変換しません。URL の形とは、`https://`、または 7 節の 9 で許可したテスト用の `http://` で始まることです。
- **フォルダーを表す置換は、その OS の区切り文字を使ったフルパスに展開します。** インストール記録に書き込むときは、ルートの部分を `{root}` に戻します（[03-architecture.md](03-architecture.md) の 7.1 節）。
- **マニフェストでは、パスの区切りを `/` で書きます。** Windows 向けの定義でも同じです。本体は、次の値をパスとして扱い、Windows では `/` を `\` に直します。
  - `[bins]` の `dirs` と `shared_dirs`、`[[install.post]]` のパス。これらは、常にパスです。インストール記録の `bin_dirs` と `bins` には、ルートからの相対パスを、`/` のまま書きます（[03-architecture.md](03-architecture.md) の 7.1 節）。
  - `[bins.launch]` の配列の要素、`[env]` の値、`config.toml` の `[tools.<名前>.env]` の値、`[install]` の `params` の値のうち、フォルダーを表す置換で始まるもの。値の全体をパスとして扱います。
- **それ以外の値は、変えません。** `RUSTUP_TOOLCHAIN = "{version}-{opt.host}"` や `--require` のような、パスでない値が当たります。フォルダーを表す置換が値の途中にある場合と、`[notes]` の文では、置換の部分だけがその OS の区切り文字になり、前後の文字は変わりません。

## 6. 内蔵処理

`type = "builtin"` で呼び出せる処理は、次のものだけです。

| 名前 | 種類 | 使うツール | 働き | 返す置換 |
|---|---|---|---|---|
| `adoptium` | バージョン一覧 | `java` | Adoptium の API から Temurin のリリースを取得し、バージョン、ダウンロード URL、チェックサムを返します。 | `{url}`、`{sha256}` |
| `dotnet` | バージョン一覧 | `dotnet` | .NET のリリース情報（チャネルの索引と、チャネルごとの一覧）から SDK のバージョン、ダウンロード URL、チェックサムを返します。 | `{url}`、`{sha512}` |
| `pbs` | バージョン一覧 | `python`（Linux） | python-build-standalone のリリースから、バージョンと、それを含むリリースの対応を作ります。 | `{tag}` |
| `rustup` | インストール | `rust` | rustup をルート内に用意し、指定のツールチェーンを入れます。ホストが `x86_64-pc-windows-gnu` の場合は、ルート内の cargo の設定ファイルがなければ作ります（[08-tools.md](08-tools.md) の `rust`）。 | — |
| `android-sdk` | バージョン一覧 | `android-sdk` | Android のリポジトリ情報（XML）から、コマンドラインツールのバージョン、ビルド番号、チェックサムを返します。 | `{build}`、`{sha1}` |

「返す置換」は、検証（7 節の 8）で、その内蔵処理を使うマニフェストの `[install]` で使える名前として扱います。

内蔵処理が受け取る `params` は、次のとおりです。

| 名前 | 受け取る `params` |
|---|---|
| `rustup` | `host`（必須）、`profile`（省略時は `default`） |
| `adoptium`、`dotnet`、`pbs`、`android-sdk` | なし |

- `host` は、ツールチェーンのホストの名前です（`x86_64-pc-windows-gnu` など）。
- `profile` は、rustup のプロファイルの名前です。内蔵処理は、`rustup toolchain install` にそのまま渡します。同梱のマニフェストは、`default` に固定します。利用者が切り替える選択肢は、設けません（[08-tools.md](08-tools.md) の `rust`）。

各処理の詳細は [08-tools.md](08-tools.md) の該当するツールの節に書きます。内蔵処理は、次の形で実装します。

### 6.1 共通の規則

- `params` の値は、文字列です。6 節の表にない名前を書いた場合と、必須の名前がない場合は、検証でエラーにします。
- **現在の OS・CPU は、本体が識別子（4.2 節）で渡します。** 配布元での呼び名（`win-x64`、`x86_64-unknown-linux-gnu` など）への対応は、内蔵処理の中に持ちます。`vars` や `params` で渡す必要はありません。対応を持たない OS・CPU で呼ばれた場合は、エラーにします。
- **内蔵処理も、書き込む場所はルート内に限ります。**
- **内蔵処理が実行するプログラムは、自分がルート内に置いたものに限ります**（`rustup` が使う `rustup-init` と `rustup`）。マニフェストに書かれた値を、実行するプログラムの名前として使いません。
- 内蔵処理が行うダウンロードは、[03-architecture.md](03-architecture.md) の 5 節のダウンロードの規則に従います。検証の方法は、処理ごとに [08-tools.md](08-tools.md) に定めます。
- **配布元の URL は、内蔵処理ごとに 1 か所で定義し、呼び出す側から差し替えられる形で実装します。** テスト用の配布サーバーに向けて確かめるためです。`[install.checksum]` の `source = "github"` が使う、GitHub の API の URL も、同じ扱いです。差し替えの方法は、[10-roadmap.md](10-roadmap.md) の 9 節に定めます。利用者が差し替える手段（設定、環境変数）は、設けません。

### 6.2 バージョン一覧の処理

- バージョンごとに「バージョン、置換として使える値の表」を返します。返した値は、`[versions.fields]` と同じように `[install]` で参照できます。
- `min_version` の適用、並べ替え、キャッシュへの保存（4.4 節）は、ほかの方式と同じように、本体が行います。
- 内蔵処理が自分のために使う補助のキャッシュは、`cache/versions` に置きます（ファイル名と扱いは [03-architecture.md](03-architecture.md) の 7.5 節）。

### 6.3 インストールの処理

インストールの処理は、インストールとアンインストールの 2 つの操作を持ちます。

インストールの流れは、次のとおりです。`archive` の流れ（[03-architecture.md](03-architecture.md) の 5 節）と違い、内蔵処理の呼び出しから記録までの全体を、排他ロックの中で行います。

```text
1. マニフェストを読み、現在の OS・CPU 向けの定義を確定する
2. バージョンが一覧に存在するか確認する（キャッシュがあれば使う）
3. 排他ロックを取る
4. インストール済みでないことを確かめる
   （インストール記録のないインストール先のフォルダーが残っていれば、tmp へ移す）
5. 内蔵処理の「インストール」を呼ぶ
   （内蔵処理は、必要なダウンロードと検証、データフォルダーへの書き込みを行い、最後にインストール先のフォルダーを作る）
6. 実行ファイルを調べ、インストール記録と、共有フォルダーの記録を書く
7. shim を作り、索引を更新する
8. 排他ロックを放す
```

- **全体を排他ロックの中で行うのは、内蔵処理が、全バージョンで共有するデータフォルダー（`data/<ツール>`）を書き換えるためです。** 同じツールのインストールやアンインストールが、同時に 2 つ動いてはいけません。そのためのロックを別に設けることはせず、今ある排他ロックを使います。
- この間、ほかの書き込みを行うコマンドは待たされ、30 秒を過ぎると終了コード 7 で終了します（[03-architecture.md](03-architecture.md) の 8 節）。shim による起動は、ロックを取らないので、影響を受けません。shim が依頼する自動の作り直しは、待たずに終わり、次の実行のときに、もう一度依頼されます。
- **本体が渡すもの**は、バージョン、OS・CPU の識別子、置換を展開した `params`、インストール先・データ・キャッシュの各フォルダーのパス、進捗の通知先です。
- **内蔵処理が返すもの**は、次の 2 つです。
  - 共有フォルダーに置いた「ツール本体のコマンド」の名前の一覧。インストール記録の `base` に加えるためです（[05-shim.md](05-shim.md) の 10 節）。
  - 案内（4.9 節）の後に加える文。日本語と英語の組で、なくてもかまいません。
- **内蔵処理の責任範囲**は、インストール先のフォルダーを作ることと、`[bins]` と `[env]` に従って記録が作れる状態にすることです。
- **途中で失敗した場合**は、インストール先のフォルダーができていれば `tmp` へ移し、インストール記録を書かずに、ロックを放して失敗を報告します。データフォルダーに書いたものは、そのまま残します。インストールの操作は、途中で失敗した後にもう一度呼ばれても成功するように作ります。利用者には、同じコマンドでやり直せることを伝えます（[03-architecture.md](03-architecture.md) の 5 節）。
- **アンインストール**は、排他ロックの中で、内蔵処理の「アンインストール」を呼びます。成功した後に、インストール先のフォルダーとインストール記録を削除し、shim を更新します。内蔵処理が失敗した場合は、インストール記録を残して、エラーにします。

## 7. 検証

マニフェストを読み込むとき、次のことを検査します。1 つでも満たさなければ、そのマニフェストはエラーです。

1. TOML として正しい。
2. 未知の項目がない。`type` や `source` の値によって書けなくなる項目も、未知の項目として扱う（`type = "builtin"` の `[install]` に書いた `checksum` や `post` など）。
3. 必須の項目がある（合成した後の定義に対して検査する。4.10 節）。
4. `schema` が `1` である。
5. `name` が規則どおりで、ファイル名と一致する。使えない名前（`downloads`、`versions`、`anyver`、`anyver-shim`）でない。
6. `[platforms]` が 1 つ以上ある。識別子が、4.2 節に挙げた 4 つのいずれかである。
7. 正規表現が正しく、必要な場所に `version` グループがある。
8. すべての置換が、その場所で使える名前である（5.2 節）。同じ名前の置換を、2 か所で定義していない（5.1 節）。`[[install.post]]` の `write` の `content` など、置換を適用しない項目は、検査しない。
9. URL が `https://` で始まる（`http://127.0.0.1` と `http://localhost` はテスト用に許可する）。置換で組み立てる URL と、配布元の索引から取り出した URL（`next` の値、`{url}` など）は、展開した後、取得する前に同じ検査を行う。`next` の値が相対 URL の場合は、絶対 URL に直した後で検査する（4.4 節）。
10. `handler` が 6 節の名前で、種類（バージョン一覧、インストール）が合っている。`params` の名前が、その内蔵処理が受け取るものであり、必須の名前がある。
11. `[[install.post]]` の各手順に、`move`、`delete`、`mkdir`、`write` のうち 1 つだけがある。パスがインストール先の外を指していない。
12. `[[overrides]]` の `versions` が正しい書式である。`platforms` が、このマニフェストの定義している識別子である。`[[overrides]]` に `shared_dirs` が書かれていない。
13. `shared_dirs` が、ルート内の、インストール先（`installs`）以外の場所を指している。バージョンや選択肢によって変わる置換を含まない。
14. `launch` の各配列が 1 つ以上の要素を持ち、先頭の要素が `{install_dir}` で始まる、インストール先の中のパスである。Windows 向けの定義では、先頭の要素の拡張子が `.exe` または `.com` である。
15. `[notes]` を書く場合は、`en` がある。
16. `default_version` を書く場合は、`latest`、または、数字と `.` だけでできた前方一致の形である。
17. `console_utf8` を書く場合は、文字列の配列である。
18. 各項目の値の型と、選べる値（`type`、`format`、`algorithm`、`source`）が、4 節の定義に合っている。
19. `aliases` と `requires` の各要素、`vars` と `[options]` の名前が、それぞれの文字の規則に合っている。
20. `dirs` の各要素が、インストール先の中を指す相対パスである。
21. `[env]` に PATH が書かれていない。

検査の範囲は、次のとおりです。

- **OS・CPU**: そのマニフェストが `[platforms]` で定義している、すべての OS・CPU について検査します。現在の OS・CPU だけではありません。現在の OS・CPU を定義していないことは、エラーではありません（4.2 節）。
- **`[[overrides]]`**: 基本の定義に `[platforms]` を合成したものを検査します。加えて、`[[overrides]]` を 1 つずつ単独で当てた定義を、その `[[overrides]]` が対象にする OS・CPU ごとに検査します。複数の `[[overrides]]` が同時に当たる組み合わせは、読み込み時には検査しません。
- **インストールのとき**: そのバージョンの定義を合成した後（4.10 節）に、3、8、9、14 をもう一度検査します。満たさなければ、インストールをエラーにします。
- **他のマニフェストとの関係**は、検査しません。`aliases` の重なりと、`requires` に書いた名前のマニフェストがあるかどうかが、これに当たります。あるマニフェストの誤りが、他のツールに影響しないようにするためです（2 節）。
- **配布元の内容**は、検査しません。URL が実在するか、JSON の項目名が合っているか、などです。

同梱のマニフェストは、それぞれが定義しているすべての OS・CPU についてこの検証を通ることを、自動テストで確認します。

## 8. 例

いずれも、同梱のマニフェストの全文です。CMake の例だけは、`[[overrides]]` の書き方を示すために、同梱のものと 1 か所が違います（違いは、例の前に示します）。

### Go（JSON の索引、チェックサムを索引から取得）

```toml
schema = 1
name = "go"
display_name = "Go"
description = "Go programming language"
homepage = "https://go.dev/"
aliases = ["golang"]

[platforms.windows-x64]
vars = { os = "windows", arch = "amd64", ext = "zip" }

[platforms.linux-x64]
vars = { os = "linux", arch = "amd64", ext = "tar.gz" }

[versions]
type = "json"
url = "https://go.dev/dl/?mode=json&include=all"
list = "@this"
version = "version"
pattern = '^go(?P<version>\d+\.\d+(\.\d+)?)$'
where = 'files.#(filename=="go{version}.{os}-{arch}.{ext}")'

[versions.fields]
sha256 = 'files.#(filename=="go{version}.{os}-{arch}.{ext}").sha256'

[install]
type = "archive"
url = "https://go.dev/dl/go{version}.{os}-{arch}.{ext}"
strip_components = 1

[install.checksum]
algorithm = "sha256"
source = "value"
value = "{sha256}"

[bins]
dirs = ["bin"]
shared_dirs = ["{data_dir}/gopath/bin"]
auto_reshim = true

[env]
GOPATH = "{data_dir}/gopath"
GOCACHE = "{cache_dir}/build"
GOENV = "{data_dir}/env"
GOTOOLCHAIN = "local"
# 親から受け取った値が残っていると、別の場所を使ってしまう変数を取り除く
GOROOT = ""
GOBIN = ""
GOMODCACHE = ""
```

### Python（OS ごとに入手元が違う、`launch` のコマンド）

Windows と Linux で、バージョン一覧の取得方法と入手元が違います。`[versions]` と `[install]` を、`[platforms]` の側にだけ書いています（必須の項目の検査は、合成した後に行われます。4.10 節）。

```toml
schema = 1
name = "python"
display_name = "Python"
description = "Python programming language"
homepage = "https://www.python.org/"
default_version = "3.14"    # バージョンを省略したときに使う系列（値は、公開のたびに見直す。方針は 08-tools.md の python）

# ---- Windows: python.org の zip 形式のパッケージ ----
[platforms.windows-x64]

[platforms.windows-x64.versions]
type = "json"
url = "https://www.python.org/ftp/python/index-windows.json"
# 通常版（PythonCore）の 64 ビットの zip だけを残す。末尾が t-amd64.zip のものは別の種類なので除く
list = 'versions.#(company=="PythonCore")#|#(url%"*-amd64.zip")#|#(url!%"*t-amd64.zip")#'
version = "sort-version"
pattern = '^(?P<version>\d+\.\d+\.\d+)$'
next = "next"

[platforms.windows-x64.versions.fields]
url = "url"
sha256 = "hash.sha256"

[platforms.windows-x64.install]
type = "archive"
url = "{url}"

[platforms.windows-x64.install.checksum]
algorithm = "sha256"
source = "value"
value = "{sha256}"

[platforms.windows-x64.bins]
dirs = [".", "Scripts"]

[platforms.windows-x64.bins.launch]
pip = ["{install_dir}/python.exe", "-m", "pip"]
pip3 = ["{install_dir}/python.exe", "-m", "pip"]
python3 = ["{install_dir}/python.exe"]

# パイプへの出力を UTF-8 にする（3.15 以降は、指定がなくても UTF-8。コンソールへの表示には影響しない）
[platforms.windows-x64.env]
PYTHONIOENCODING = "utf-8"

# ---- Linux: python-build-standalone ----
[platforms.linux-x64]
vars = { triple = "x86_64-unknown-linux-gnu" }

[platforms.linux-x64.versions]
type = "builtin"
handler = "pbs"
min_version = "3.11.0"      # Windows と対象をそろえる（3.10 以前はサポートが終了している）

[platforms.linux-x64.install]
type = "archive"
url = "https://github.com/astral-sh/python-build-standalone/releases/download/{tag}/cpython-{version}+{tag}-{triple}-install_only.tar.gz"
strip_components = 1

[platforms.linux-x64.install.checksum]
algorithm = "sha256"
source = "url"
url = "https://github.com/astral-sh/python-build-standalone/releases/download/{tag}/SHA256SUMS"
format = "sums"

[platforms.linux-x64.bins]
dirs = ["bin"]

# ---- 共通 ----
[bins]
auto_reshim = true

[env]
PIP_CACHE_DIR = "{cache_dir}/pip"
PYTHONUSERBASE = "{data_dir}/userbase"
PYTHONHOME = ""
```

- `launch` の配列が 1 要素だけの場合は、別名になります（`python3` は `python.exe` をそのまま起動します）。Windows の配布物には `python3.exe` がないので、別名として用意しています。
- `list` の絞り込みの書き方と、索引の項目名（`sort-version` など）は、要検証です（[11-decisions.md](11-decisions.md) の V-08。フェーズ 2a で、実際の索引で確かめます）。1 つのパスで書けない場合は、[10-roadmap.md](10-roadmap.md) の 3 節の手順で決定を記録し、書式を見直します。

### CMake（Git のタグ、バージョンによる上書き）

同梱の `cmake` のマニフェストは、`[versions]` に `min_version = "3.20.0"` を書いて、それより古いバージョンを対象外にします（[08-tools.md](08-tools.md) の `cmake`）。次の例は、`[[overrides]]` の書き方を示すためのものです。`min_version` を書く代わりに、古いバージョンのファイル名に合わせる `[[overrides]]` を書いています。同梱のマニフェストとの違いは、この 1 か所だけです。

```toml
schema = 1
name = "cmake"
display_name = "CMake"
description = "Cross-platform build system generator"
homepage = "https://cmake.org/"

[platforms.windows-x64]
vars = { os = "windows", arch = "x86_64", ext = "zip" }

[platforms.linux-x64]
vars = { os = "linux", arch = "x86_64", ext = "tar.gz" }

[versions]
type = "git-tags"
repo = "https://github.com/Kitware/CMake"
pattern = '^v(?P<version>\d+\.\d+\.\d+)$'

[install]
type = "archive"
url = "https://github.com/Kitware/CMake/releases/download/v{version}/cmake-{version}-{os}-{arch}.{ext}"
strip_components = 1

[install.checksum]
algorithm = "sha256"
source = "url"
url = "https://github.com/Kitware/CMake/releases/download/v{version}/cmake-{version}-SHA-256.txt"
format = "sums"

[bins]
dirs = ["bin"]

# 3.20 より前はファイル名の形が異なる、という場合の書き方（値は説明用。実際の形は要検証。11-decisions.md の V-14）
[[overrides]]
versions = "<3.20.0"
platforms = ["windows-x64"]
vars = { os = "win64", arch = "x64" }
```

### Ninja（チェックサムのファイルがない配布物）

```toml
schema = 1
name = "ninja"
display_name = "Ninja"
description = "Small build system with a focus on speed"
homepage = "https://ninja-build.org/"

[platforms.windows-x64]
vars = { asset = "ninja-win.zip" }

[platforms.linux-x64]
vars = { asset = "ninja-linux.zip" }

[versions]
type = "git-tags"
repo = "https://github.com/ninja-build/ninja"
pattern = '^v(?P<version>\d+\.\d+\.\d+)$'

[install]
type = "archive"
url = "https://github.com/ninja-build/ninja/releases/download/v{version}/{asset}"

[install.checksum]
algorithm = "sha256"
source = "github"
repo = "ninja-build/ninja"
tag = "v{version}"
asset = "{asset}"

[bins]
dirs = ["."]
console_utf8 = ["ninja"]     # Windows: 実行中だけ、コンソールの出力コードページを 65001 にする

# 1.11 より前は、UTF-8 で出力しないので、切り替えない
[[overrides]]
versions = "<1.11.0"
bins = { console_utf8 = [] }
```

### Rust（内蔵処理）

```toml
schema = 1
name = "rust"
display_name = "Rust"
description = "Rust toolchain (managed through rustup)"
homepage = "https://www.rust-lang.org/"

[platforms.windows-x64]
vars = { default_host = "x86_64-pc-windows-gnu" }

[platforms.windows-x64.notes]
en = """
Crates that compile C or C++ code need a MinGW toolchain: anyver use winlibs
Keep winlibs set for the whole PC (the default of "anyver use"). Where winlibs is installed but not set, Rust fails to link.
For clang or libclang (bindgen), use winlibs-llvm instead of winlibs."""
ja = """
C や C++ を含むクレートのビルドには MinGW が必要です: anyver use winlibs
winlibs は、PC 全体に設定したままにしてください（anyver use の既定）。winlibs を入れてあるのに設定していない場所では、Rust のリンクが失敗します。
clang や libclang（bindgen）も使う場合は、winlibs の代わりに winlibs-llvm を入れます。"""

[platforms.linux-x64]
vars = { default_host = "x86_64-unknown-linux-gnu" }

[platforms.linux-x64.notes]
en = "Linking needs a C compiler: sudo apt install build-essential"
ja = "リンクに C コンパイラーが必要です: sudo apt install build-essential"

[options.host]
default = "{default_host}"
description = "Host triple of the toolchain"

[versions]
type = "text"
url = "https://static.rust-lang.org/manifests.txt"
pattern = 'channel-rust-(?P<version>\d+\.\d+\.\d+)\.toml'

[install]
type = "builtin"
handler = "rustup"

[install.params]
host = "{opt.host}"
profile = "default"

[bins]
dirs = []
shared_dirs = ["{data_dir}/cargo/bin"]
auto_reshim = true

[env]
RUSTUP_HOME = "{data_dir}/rustup"
CARGO_HOME = "{data_dir}/cargo"
RUSTUP_TOOLCHAIN = "{version}-{opt.host}"
```

- Windows 向けの案内は、gnu のホストを前提にした文です。利用者がホストを msvc に変えた場合には当てはまりませんが、同じ文を表示します。案内を選択肢の値で変える仕組みは、設けていません（4.9 節）。仕様を増やさないためです。
- `[install.params]` の `profile` は、`default` に固定しています（6 節）。
- 案内の内容と、内蔵処理 `rustup` が案内の後に加える文は、[08-tools.md](08-tools.md) の `rust` に示します。

## 9. 新しいツールを追加する手順

1. 配布元を調べ、次のことを確認します。
   - バージョンの一覧をどこから得られるか（JSON、Git のタグ、テキスト）。
   - OS・CPU ごとのダウンロード URL の形。バージョンによって形が変わっていないか。
   - チェックサムの提供方法。
   - 配布物の形式が、zip、tar.gz、tar.xz のいずれかであるか（4.5 節）。
   - 圧縮ファイルの中の先頭フォルダーの有無。
   - 実行ファイルのあるフォルダー。
   - ユーザーフォルダーにデータを作るか。その場所を変える環境変数は何か。
   - 展開しただけで使えるか。別のソフトウェア、OS の設定、個別の設定ファイルを必要としないか。空白や非 ASCII 文字を含むパスで動くか（[13-tool-setup.md](13-tool-setup.md) の観点で調べ、同資料に追記します）。
   - 初めて使う人に勧める系列があるか（長期サポートの系列など）。あれば、`default_version` に書きます。
2. `<ルート>/config/manifests/<名前>.toml` を書きます。
3. `anyver doctor` で、マニフェストの誤りがないことを確認します。
4. `anyver list <名前> --remote --refresh` で、バージョンの一覧が得られることを確認します。
5. `anyver install <名前> latest` で、インストールできることを確認します。
6. `anyver use <名前> <バージョン>` の後、コマンドが動くことを確認します。バージョンを省略した `anyver use <名前>` で、意図した系列が入ることも確認します。

マニフェストで表現できない場合は、内蔵処理の追加を検討します。インストールの途中でプログラムの実行が必要な場合などです。その前に、[10-roadmap.md](10-roadmap.md) の 3 節の手順で決定を記録してください。
