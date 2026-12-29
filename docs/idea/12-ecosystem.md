# 12. パッケージ管理コマンドと VS Code での動作

多くの開発ツールは、別の実行ファイルを入れて動かす機能を持っています（`npm install -g`、`npx`、`pip install`、`go install`、`cargo install` など）。また VS Code では、ターミナル、拡張機能、タスク、デバッガーが、それぞれ違う方法でツールを探します。この資料は、これらの場面で anyver がどう動くかを示し、確認の状況と受け入れ試験を定めます。

動きの定義は、[03-architecture.md](03-architecture.md)、[04-cli.md](04-cli.md)、[05-shim.md](05-shim.md)、[06-shell-integration.md](06-shell-integration.md)、[07-manifest.md](07-manifest.md)、[08-tools.md](08-tools.md) にあります。この資料は、それらを場面に当てはめた結果です。食い違いを見つけた場合は、上記の資料を正とし、この資料を直してください。

ただし、次の内容は、この資料が定義元です。ほかの資料は、ここを参照します。

- 1 節: 確認の区分（[02-research.md](02-research.md)、[08-tools.md](08-tools.md)、[13-tool-setup.md](13-tool-setup.md) も、この区分を使います）
- 3.7 節: ツール自身が持つ、更新・切り替え・削除のコマンドの扱い
- 3.8 節: anyver 以外の方法で入れた npm・yarn・pnpm との共存
- 4 節: VS Code での動きと設定
- 5 節と 6 節: 試験（PK-xx、VC-xx）

ツールが必要とする別のソフトウェアや個別の設定（Visual Studio Build Tools、WinLibs、cargo の設定ファイルなど）は、[13-tool-setup.md](13-tool-setup.md) にまとめます。

この資料では、`winlibs` と `winlibs-llvm` の両方に当てはまる条件を、「MinGW のツール」と書きます（どちらか一方を設定します。定義は [README.md](README.md) の用語の表と、[08-tools.md](08-tools.md) の `winlibs-llvm`）。コマンドの例は、`winlibs` で書きます。

## 1. 確認の状況

この資料の内容は、2026-12-22 の調査に基づきます（`winlibs-llvm` に関する内容は、2026-12-23 の調査。yarn、corepack、pnpm に関する内容は、2026-12-24 の調査）。各項目に、次の区分を付けます。区分の定義は、ここに 1 か所だけ置きます。

| 区分 | 意味 |
|---|---|
| 確認済み | 公式の文書、ソースコードなどの出典で確かめた。出典は `[n]` で示す（番号は [02-research.md](02-research.md) の 9 節の一覧）。 |
| 実機で確認 | 開発用の PC で、anyver を使わずに確かめた。 |
| 推定 | 出典と仕組みから導いた見込み。実機では確かめていない。 |
| 要検証 | 実装のフェーズで確かめる。検証項目（V-xx。[11-decisions.md](11-decisions.md) の 4 節）か、試験の番号を付ける。 |
| 仕様 | anyver の仕様として定めた動き。実装後に試験で確かめる。 |

- 「開発用の PC」は、調査で実機の確認に使った PC です（[02-research.md](02-research.md) の 1 節）。
- 実機で確かめる必要がある事項は、すべて「要検証」と書き、番号を付けます。「要確認」「未検証」という語は使いません。
- 1 つの項目に、複数の区分を書く場合があります。たとえば「確認済み（npm の動き）[82]。anyver 側は仕様（PK-03）」は、npm の動きを出典で確かめたこと、anyver の動きは仕様として定め、PK-03 で確かめることを示します。
- 「推定」と「仕様」に添えた試験の番号（PK-xx、VC-xx、S-xx）と検証項目の番号は、その項目を確かめる試験と検証項目です。

**anyver は未実装なので、anyver の shim を使った実機での確認は、まだ行っていません。** 「推定」「要検証」「仕様」の項目は、5 節と 6 節の試験と、[11-decisions.md](11-decisions.md) の 4 節の検証項目で確かめます。試験は [10-roadmap.md](10-roadmap.md) の各フェーズの受け入れ基準に含めています。確かめた後は、この資料の該当する項目の区分と内容を、結果に合わせて直します。

## 2. 前提となる規則

この資料の説明は、次の 5 つの規則の上に成り立ちます。

| 番号 | 規則 | 内容 | 定義する資料 |
|---|---|---|---|
| R1 | shim は PATH を変えない | shim は、子プロセスの PATH を並べ替えず、本物のフォルダーも加えません。`node_modules/.bin` や仮想環境のように、利用者やツールが shims より前に置いたフォルダーは、そのまま優先されます。 | [05](05-shim.md) の 4 節 |
| R2 | 設定を子へ引き継ぐ | shim は、起動された場所のプロジェクト設定を、環境変数 `ANYVER_INHERIT` で子プロセスへ伝えます。子が、プロジェクト設定のない場所（キャッシュや一時フォルダー）から別のコマンドを呼んでも、同じバージョンが使われます。 | [03](03-architecture.md) の 3 節 |
| R3 | 共有フォルダー | `npm install -g`、`go install`、`cargo install` などで入れたコマンドは、ツールのバージョンに関係なく、ツールごとに 1 つのフォルダーに入ります（マニフェストの `shared_dirs` で定めます）。どのバージョンを選んでいても使えます。 | [05](05-shim.md) の 10 節、[07](07-manifest.md) |
| R4 | 既にあるコマンドを置き換えない | パッケージが持ち込んだコマンドは、ツール本体のコマンドや、PC に既にある同名のコマンドを置き換えません。 | [05](05-shim.md) の 10 節 |
| R5 | 環境変数は上書きし、妨げになるものは取り除く | shim は、マニフェストが定める環境変数を、親から受け取った値に関係なく設定します。別のインストール先を指す変数（`GOROOT`、`PYTHONHOME` など）は取り除きます。 | [07](07-manifest.md) の 4.7 節 |

## 3. パッケージ管理コマンド

### 3.1 一覧

| ツール | コマンドを入れる操作 | 入る場所 | 範囲 | 実行時に使われるもの |
|---|---|---|---|---|
| `node` | `npm install -g <パッケージ>` | `<ルート>/data/node/npm`（Linux はその下の `bin`） | 全バージョンで共有 | その場所で有効な Node.js |
| `node` | `npx <パッケージ>`、`npm exec` | `<ルート>/cache/node/_npx`（一時的な置き場） | — | 同上 |
| `node` | プロジェクトでの `npm install`（`node_modules/.bin`） | プロジェクトの中 | プロジェクト | 同上。anyver は関与しません |
| `python` | `pip install <パッケージ>` | `<インストール先>/Scripts`（Linux は `bin`） | Python のバージョンごと | 入れた先の Python |
| `python` | 仮想環境の中での `pip install` | 仮想環境の中 | 仮想環境 | 仮想環境の Python。anyver は関与しません |
| `go` | `go install <パッケージ>@<バージョン>` | `<ルート>/data/go/gopath/bin` | 全バージョンで共有 | 単体の実行ファイル（Go を必要としません） |
| `rust` | `cargo install <クレート>` | `<ルート>/data/rust/cargo/bin` | 全バージョンで共有 | 単体の実行ファイル |
| `dotnet` | `dotnet tool install -g <ツール>` | `<ルート>/data/dotnet/home/.dotnet/tools` | 全バージョンで共有 | その場所で有効な .NET |
| `dart` | `dart pub global activate <パッケージ>` | `<ルート>/data/dart/pub-cache/bin` | 全バージョンで共有 | その場所で有効な Dart |
| `flutter` | `flutter pub global activate <パッケージ>` | `<ルート>/data/flutter/pub-cache/bin` | 全バージョンで共有 | その場所で有効な Flutter |
| `pnpm` | `pnpm add -g <パッケージ>`（`anyver exec` 経由で実行します。3.7 節） | `<ルート>/data/pnpm/bin` | 全バージョンで共有 | その場所で有効な Node.js（Node.js のパッケージの場合） |

- 「全バージョンで共有」の行の「入る場所」は、マニフェストの `shared_dirs` で定める共有フォルダーです（R3）。場所の定義は、[08-tools.md](08-tools.md) の各ツールの表にあります。
- `dart` と `flutter` は、置き場が別です（[08-tools.md](08-tools.md) の `flutter`）。

共通の動きは次のとおりです。

- **入れた直後から使えます。** コマンドを入れる操作（`npm`、`pip`、`go`、`cargo` など）は shim を通るので、終了時に shim が実行ファイルの増減を検出し、新しい shim を作ります（[05-shim.md](05-shim.md) の 8 節）。Linux でも同じです。自動 reshim が有効なツールのコマンドでは、Linux の shim も、本物の終了を待って確認します（[05-shim.md](05-shim.md) の 9 節。DEC-64）。
- **共有のコマンドも、そのツールのバージョンが設定されている場所でだけ動きます。** たとえば `go install` で入れた `gopls` は、`go` のバージョンがプロジェクト設定にもグローバル設定にもない場所では、素通しになります（PATH 上に別の `gopls` がなければ、E4 のエラーです）。`go` を PC 全体に設定しておけば（オプションなしの `anyver use go`）、どこでも動きます。
- **`python` だけはバージョンごとです。** pip は、パッケージを Python のインストール先の中に入れる仕組みだからです。別のバージョンを指定したプロジェクトでは、そのバージョンにも入れるか、仮想環境を使います。

### 3.2 Node.js

| 場面 | 動き | 区分 |
|---|---|---|
| `npm install -g typescript` | `<ルート>\data\node\npm` に `tsc.cmd`、`tsc.ps1`、`tsc`（拡張子なし）と `node_modules\typescript` が作られます。置き場は、環境変数 `npm_config_prefix` で指定します。環境変数は `~/.npmrc` の設定より優先されます。 | 確認済み [79][80] |
| 入れた後の shim | `npm` の shim が、終了時に共有フォルダーの変化を検出し、`tsc.exe` の shim を作ります。`.ps1` と拡張子のないファイルは shim の対象にしません。 | 仕様（PK-01） |
| `tsc` の実行 | shim `tsc.exe` が Node.js のバージョンを決め、cmd を介して `tsc.cmd` を起動します。`tsc.cmd` は、隣に `node.exe` がなければ PATH の `node` を使います。PATH の `node` は shim なので、同じ場所で同じバージョンに解決されます。 | 確認済み（`.cmd` の中身）[81] |
| Node.js のバージョンを変えた後 | 共有フォルダーのコマンドは、どのバージョンを選んでいても使えます。実行には、その場所で有効な Node.js が使われます。 | 仕様（PK-02） |
| `npx <パッケージ>` | パッケージは `<ルート>\cache\node\_npx\<ハッシュ>` に入り、コマンドは利用者のカレントフォルダーで実行されます。 | 確認済み [84] |
| `npx` や `npm install -g` が動かすインストールスクリプト | スクリプトは、パッケージ自身のフォルダー（キャッシュや共有フォルダーの中）をカレントフォルダーとして動きます。npm は、実行中の Node.js のフォルダーを PATH に加えないので、スクリプトの中の `node` は PATH から探されます。そこにはプロジェクト設定がありませんが、R2 により、`npx` を実行した場所と同じバージョンが使われます。 | 確認済み（npm の動き）[82]。anyver 側は仕様（PK-03） |
| `npm run <スクリプト>` | npm は `node_modules/.bin` を PATH の先頭に加えます。R1 により、スクリプトから呼ばれた `node` の shim がこの順序を崩さないので、プロジェクトに入れた `tsc` が、グローバルに入れた `tsc` より先に使われます。 | 確認済み（npm の動き）[82]。anyver 側は仕様（PK-04） |
| `npm` と `npx` そのもの | `npm` と `npx` は、`launch` のコマンドです。shim は、`npm.cmd` を介さず、`node.exe` に `npm-cli.js`（`npx` は `npx-cli.js`）を渡して起動します。cmd を挟まないので、Ctrl+C を押したときに「バッチ ジョブを終了しますか」という確認が anyver のせいで増えることはありません。 | 仕様（PK-05）。同梱の `npm.cmd` を使う場合と同じ結果になることは要検証（V-22） |
| `npm install -g npm@<バージョン>`（npm 自体の更新） | anyver が `npm` の起動時に読み込ませるスクリプトが、この形のコマンドを見分け、その 1 回だけ、行き先を、有効な Node.js のインストール先に変えます。同梱の npm が置き換わり、その Node.js のバージョンだけに反映されます。共有フォルダーには入りません。 | 仕様。仕組み（引数の判定と、行き先の変更）は実機で確認。実際の更新は要検証（V-30、V-43、PK-20） |
| PowerShell での解決 | PowerShell は、PATH のフォルダーを順に見て、同じフォルダーの中では `.ps1` を `.exe` より先に選びます。shims フォルダーには `.exe` しかないので、shim が選ばれます。`anyver exec` と `anyver env` の下では、共有フォルダーが PATH に入るので、npm が作った `.ps1` が選ばれ、実行ポリシーの影響を受けます（[13-tool-setup.md](13-tool-setup.md) の 3.4 節）。 | 確認済み [100] |
| yarn、corepack、pnpm | yarn は、anyver のツールではありません。`npm install -g corepack`（または、yarn 1.x だけなら `npm install -g yarn`）で入れます。共有フォルダーに入ります。corepack は、Node.js 24 までは同梱されています。25 以降は同梱されていません。`corepack enable` は、要りません（3.7 節）。pnpm は、別のツール `pnpm` です（[08-tools.md](08-tools.md) の `pnpm`）。外で入れたものがある場合の動きは、3.8 節にあります。 | 確認済み [88][222][298][309]。anyver での結果は推定（V-44、PK-23） |

注意点:

- **npm 12 以降は、依存パッケージのインストールスクリプトが既定で実行されません**（確認済み [83][303]）。`npm install -g <パッケージ>` で指定したパッケージ自身のスクリプトも、対象です。スクリプトを必要とするパッケージは、npm の案内に従って許可します（グローバルへのインストールでは、`--allow-scripts=<パッケージ名>` を付けます）。anyver の動作とは関係ありません。この扱いのために、pnpm は、npm では入れず、ツール `pnpm` を使います（3.7 節）。
- **npm 自体の更新は、`npm install -g npm@latest` を、そのまま実行します。** 更新されるのは、そのフォルダーで有効な Node.js に同梱の npm だけです。npm の各バージョンは、動かせる Node.js の範囲が決まっているので（確認済み [160]）、Node.js のバージョンごとに更新します。実行すると、anyver が、どの Node.js の npm を更新するかを 1 行で知らせます。npm の更新通知が案内するコマンドも、そのまま働きます。定義は、[08-tools.md](08-tools.md) の `node` にあります。`npm update -g` では npm 自体が更新されないこと、見分けられない形の一覧、見分けられなかった場合の対処（`anyver doctor` の D-24）も、そこに書きます。この資料では、3.7 節の表、PK-20、7 節の制限に、要点だけを書きます。
- **拡張子まで指定して `npm.cmd` を呼ぶプログラムでは、shim が使われません。** shims フォルダーにあるのは `npm.exe` だけです（[05-shim.md](05-shim.md) の 12 節。要検証 V-35）。
- **グローバルに入れたコマンドを 1 回実行すると、shim を 2 回通ります**（コマンド自身の shim と、その中から呼ばれる `node` の shim）。起動時間が問題になる場合は、`anyver exec` 経由で実行するか、プロジェクトに入れて `npm run` や `npx` から使います（[05-shim.md](05-shim.md) の 12 節）。
- **ネイティブ拡張を含むグローバルパッケージ**は、Node.js のメジャーバージョンを変えると動かなくなることがあります。`npm rebuild -g` を実行するか、入れ直します。
- **更新の確認**は `npm outdated -g`、更新は `npm update -g` で、1 回で全体に行えます（npm 自体は、対象になりません）。`npm audit` は、グローバルパッケージを検査できません（npm の仕様）。脆弱性の管理が必要なツールは、プロジェクトの `devDependencies` に入れ、ロックファイルの対象にすることを勧めます。

### 3.3 Python

| 場面 | 動き | 区分 |
|---|---|---|
| 展開した直後の Python | python.org の zip 形式のパッケージには、pip がモジュールとして入っていますが、`Scripts` フォルダーと `pip.exe` はありません。 | 確認済み [150]（配布物の中身でも確かめた） |
| `pip` の実行 | `pip` は、`launch` のコマンドです。shim は、`python.exe -m pip` として起動します。`pip.exe` を必要としないので、展開した直後から使え、ルートを移動しても動きます。 | 仕様（PK-06） |
| `pip install black` | `<インストール先>\Scripts\black.exe` が作られます。`pip` の shim が終了時に変化を検出し、`black.exe` の shim を作ります。 | 仕様（PK-07） |
| `black` の実行 | `Scripts\black.exe` は、Python の場所をフルパスで記録しています。入れた先の Python で動きます。 | 確認済み [89] |
| Python のバージョンを変えた後 | そのバージョンに `black` が入っていなければ、PATH 上の別の `black` を探し、なければ E3 のエラーで知らせます。 | 仕様（PK-08） |
| `python -m venv .venv` | 仮想環境は、作成に使った本物の Python のフォルダーを記録します（`pyvenv.cfg` の `home`）。shim の場所は記録されません。 | 確認済み（venv の実装）[91]。shim 経由での結果は推定（PK-09） |
| 仮想環境を有効にした後 | 仮想環境の `Scripts` が PATH の先頭に置かれるので、`python` と `pip` は shim を通らず、仮想環境のものが動きます。 | 推定（PATH の順序から導いた。PK-10） |
| 仮想環境が有効なシェルから、別のシェルやツールを起動した | shim は PATH を変えません（R1）。プロファイルのブロックも、shims が既に Windows のシステムフォルダーより前にあれば、PATH を変えません（[06](06-shell-integration.md) の 4 節）。そのため、入れ子のシェルでも、shim 経由で起動したツールの中でも、仮想環境が優先されたままです。成り立つ条件は、表の下に示します。 | 仕様（PK-10） |
| `pip install --user` | `<ルート>\data\python\userbase` の下に入ります。ここのコマンドは shim にしません。anyver の Python には直接書き込めるので、`--user` を使う必要はありません。 | 確認済み（置き場）[90] |
| tkinter（GUI） | Windows の配布物（3.11.0 以降のすべて）は、tkinter と IDLE を含みます。Linux の配布物は Tcl/Tk を同梱し、OS のパッケージを追加しなくても使えます（表示先は必要です）。仮想環境の中でも、元の Python の tkinter が使われます。配布物についての定義は、[08-tools.md](08-tools.md) の `python` にあります。 | 確認済み（配布物の一覧）[150][151][153]。動作は要検証（V-33、PK-19） |

仮想環境が、入れ子のシェルでも優先されたままになる条件は、次のとおりです。

- **ブロックを加えていない PC**（`anyver setup` の既定）: 常に成り立ちます。PATH を書き換えるものがないためです。
- **ブロックを加えてある PC**（`anyver setup --profile`）: ブロックを読み込んだシェル（PowerShell、Git Bash）で仮想環境を有効にした場合に、成り立ちます。shims がシステムフォルダーより後ろにあるシェル（cmd など）で有効にした場合は、そこから起動した PowerShell と Git Bash で、shims が仮想環境より前になります（7.3 節の制限）。
- **Linux**: 常に成り立ちます。ブロックは、PATH に shims があれば、PATH を変えないためです。

注意点:

- **pip で入れたコマンド（`Scripts\*.exe`）は、ルートを移動すると動かなくなります。** Python の場所をフルパスで記録しているためです。移動した場合は、パッケージを入れ直します。`python -m <モジュール>` の形は影響を受けません。仮想環境も、作成に使った Python の場所を記録しているので、同じ理由で作り直しが必要です。
- **`pipx` や `uv` で入れたツール**は、それぞれのツールが管理する場所に入ります。anyver は関与しません。
- **Windows で使えるのは、3.11.0 以降です。** 3.10 以前は対象外です（[08-tools.md](08-tools.md) の `python`）。
- **Python のバージョンを設定していない場所で `python` を実行すると、素通しになります。** Windows では、ユーザー PATH にある「アプリ実行エイリアス」（Microsoft Store を開くもの）が見つかる場合があります。anyver がない場合と同じ動きです。オプションなしの `anyver use python` で PC 全体に設定してあれば、起こりません。

### 3.4 Go

| 場面 | 動き | 区分 |
|---|---|---|
| `go install <パッケージ>@latest` | 実行ファイルは `GOBIN`、なければ `GOPATH/bin` に入ります。shim は `GOPATH` を `<ルート>\data\go\gopath` に設定し、親から受け取った `GOBIN` を取り除くので、常に `<ルート>\data\go\gopath\bin` に入ります。 | 確認済み（Go の動き）[92]。anyver 側は仕様（PK-11） |
| 入れた後の実行 | `go` の shim が終了時に変化を検出し、shim を作ります。入れたものは単体の実行ファイルなので、Go のバージョンを変えても動きます。 | 仕様（PK-12） |
| 他の OS 向けに `go install` した場合 | `GOPATH/bin` の下の `<OS>_<CPU>` フォルダーに入ります。下の階層は調べないので、shim にはなりません。 | 確認済み [92] |
| `go generate` | 指示されたコマンドは、パッケージのソースのフォルダーで実行されます。プロジェクトの中なので、プロジェクト設定で解決されます。 | 確認済み [92] |
| cgo を使うビルド | 依存パッケージの C のソースは、モジュールキャッシュ（`<ルート>\data\go\gopath\pkg\mod` の下）をカレントフォルダーとしてコンパイルされます。そこにはプロジェクト設定がありませんが、R2 により、`gcc` の shim は `go` を実行した場所の設定（MinGW のツールのバージョン）を使います。 | 確認済み（Go の動き）[93]。anyver 側は仕様（PK-13） |
| cgo の既定 | Go は、`gcc` が PATH にあれば cgo を既定で有効にします。MinGW のツールを入れると、`gcc` の shim が常に PATH にあるので、どの場所でも cgo が有効になります。MinGW のツールのバージョンを設定していない場所で、cgo を使うパッケージをビルドすると、`gcc` の shim が E4 のエラーになります。 | 確認済み（Go の動き）[147]。anyver 側は要検証（V-32） |
| 親プロセスの環境に、別の Go を指す `GOROOT`、`GOBIN`、`GOMODCACHE` がある（他の方法で入れた Go や、前身ツールが設定している場合） | shim がこれらを取り除くので、anyver の Go は影響を受けません（R5）。`GOPATH` は、anyver の値で上書きします。 | 仕様（PK-11、PK-14） |

注意点:

- `go env -w` の書き込み先（`GOENV`）は、ルート内に向けています。**他の方法で入れた Go で `go env -w` した設定（`GOPRIVATE` など）は引き継がれません。** anyver の Go で、もう一度設定します。全バージョンで共有されます。
- Go の利用状況の記録は、置き場を変える手段がないため、ユーザーの設定フォルダーに作られます（確認済み [94]。[08-tools.md](08-tools.md) の 7 節「既知の残留」）。
- **MinGW のツールは、PC 全体に設定しておくことを勧めます**（オプションなしの `anyver use winlibs` で入れれば、そうなります）。cgo を使う場所で、`gcc` のバージョンが未設定にならないようにするためです（[13-tool-setup.md](13-tool-setup.md) の 3.7 節）。cgo が不要な場合は、`CGO_ENABLED=0` を指定します。

### 3.5 Rust

| 場面 | 動き | 区分 |
|---|---|---|
| `cargo` の実行 | shim が `RUSTUP_HOME`、`CARGO_HOME`、`RUSTUP_TOOLCHAIN` を設定し、rustup の中継用の実行ファイル（`<ルート>\data\rust\cargo\bin\cargo.exe`）を起動します。 | 仕様（PK-14、PK-15） |
| `cargo` から `rustc` が呼ばれるとき | rustup の中継は、`CARGO_HOME\bin` が PATH になければ先頭に加え、`RUSTUP_TOOLCHAIN` を子へ引き継ぎます。cargo は、条件がそろえば中継を通さずにツールチェーンの `rustc` を直接起動します。anyver の `rustc` の shim が呼ばれた場合でも、R2 により同じバージョンに解決されます。 | 確認済み（rustup と cargo の動き）[95][97]。組み合わせた結果は要検証（V-24、PK-15） |
| `cargo install ripgrep` | 実行ファイルは `CARGO_HOME\bin` に入ります。rustup の中継用の実行ファイルと同じフォルダーです。`cargo` の shim が終了時に変化を検出し、`rg.exe` の shim を作ります。 | 確認済み（置き場）[99]。anyver 側は仕様（PK-16） |
| ビルドスクリプト（`build.rs`）が別のツールを呼ぶとき | スクリプトは、そのパッケージのフォルダー（依存パッケージの場合は `<ルート>\data\rust\cargo\registry` の下）をカレントフォルダーとして動きます。そこから `cmake` や `gcc` を呼んでも、R2 により、`cargo` を実行した場所の設定が使われます。 | 確認済み（cargo の動き）[98]。anyver 側は仕様（S-17。C を含むクレートでの確認は PK-21） |
| `rustup component add`、`rustup target add` | `rustup` も shim になります。`RUSTUP_TOOLCHAIN` が設定された状態で動くので、その場所で有効なバージョンに対して追加されます。 | 推定（PK-17） |
| リンク（Windows、gnu）で、MinGW のツールを入れていない場合 | Rust に同梱のリンカーが使われます。Rust だけのプロジェクトは、他に何も入れなくてもビルドできます。 | 確認済み [127][128]（PK-21） |
| リンク（Windows、gnu）で、MinGW のツールを入れてある場合 | rustc は、PATH に `x86_64-w64-mingw32-gcc.exe` があると、同梱のリンカーをやめてそれを使います。shims フォルダーにこの名前の shim があるので、rustc は shim を呼びます。その場所で MinGW のツールのバージョンが設定されていれば、WinLibs の gcc でリンクされます。設定されていなければ、shim が E4 のエラーになり、リンクが失敗します。 | 確認済み（rustc の動き）[129][131]。anyver 側は要検証（V-32、PK-22） |
| C を含むクレート（Windows、gnu） | クレートのビルドスクリプトは、PATH から `gcc` を探します。MinGW のツールの shim が使われ、R2 により、`cargo` を実行した場所の設定で解決されます。リンクも同じ WinLibs で行われます。 | 確認済み（クレートの動き）[139]。anyver 側は仕様（PK-21） |
| cargo の設定ファイル（Windows、gnu） | Rust のインストール時に、`<ルート>\data\rust\cargo\config.toml` がなければ、リンカーのオプションを 3 つ書いたファイルを作ります。cargo は、このファイルを利用者単位の設定として読みます。ファイルの内容と作る条件は、[08-tools.md](08-tools.md) の `rust` に定義します。 | 仕様（PK-21）。必要になる場面は要検証（V-31） |

注意点:

- **バージョンの追加と切り替えは、`anyver install rust` と `anyver use rust` で行います。** rustup のコマンドごとの動きは、3.7 節にあります。`rustup toolchain install` は、anyver の記録と食い違う状態を作ります。`rustup default` は、効きません。`rustup update` は、何も変えません。
- 利用者が環境変数 `CARGO_INSTALL_ROOT` を設定している場合、`cargo install` の行き先はそちらになり、shim は作られません（確認済み [99]）。
- **MinGW のツールは、PC 全体に設定しておくことを勧めます**（オプションなしの `anyver use winlibs` で入れれば、そうなります）。`anyver install` で入れただけの場合や、`-l` でプロジェクトにだけ設定した場合は、設定のない場所で、Rust のリンクが失敗します。`anyver doctor` の D-22 が検出します。入れてあるものを PC 全体に設定するには、`anyver use winlibs <入れてあるバージョン>` を実行します。バージョンは、`anyver list winlibs` で確かめます。バージョンを省略すると、最新版が選ばれ、入れてあるものより新しければ、ダウンロードされます。理由と根拠は、[13-tool-setup.md](13-tool-setup.md) の 3.7 節と 4.1 節にあります。
- **cargo の設定ファイルの副作用**: プロジェクトの `.cargo/config.toml` の `[build] rustflags` が読まれなくなります。プロジェクトでオプションを足す場合は、`[target.x86_64-pc-windows-gnu]` の `rustflags` に書きます。環境変数 `RUSTFLAGS` を設定すると、設定ファイルの `rustflags` はすべて無視されます（確認済み [138]。[13-tool-setup.md](13-tool-setup.md) の 4.1 節）。
- msvc 版を使う方法は、[08-tools.md](08-tools.md) の `rust` に書きます。

### 3.6 .NET、Dart、Flutter

| 場面 | 動き | 区分 |
|---|---|---|
| `dotnet tool install -g <ツール>` | `<ルート>\data\dotnet\home\.dotnet\tools` に入り、shim になります。ツールの実行ファイルは .NET の場所を必要としますが、shim が `DOTNET_ROOT` を設定するので動きます。 | 推定（PK-27） |
| ビルドした実行ファイル（`bin\Debug\...\app.exe`）を直接実行する | shim を通らないので、`DOTNET_ROOT` が設定されません。.NET の実行環境を PC の既定の場所から探し、見つからなければ起動に失敗します。`dotnet run`、`dotnet app.dll`、または `anyver exec -- .\app.exe` で実行します（[13-tool-setup.md](13-tool-setup.md) の 3.6 節）。 | 推定（PK-27） |
| `dart pub global activate <パッケージ>` | `<ルート>\data\dart\pub-cache\bin` に入り、shim になります。 | 推定（PK-28） |
| `flutter pub global activate <パッケージ>` | `<ルート>\data\flutter\pub-cache\bin` に入り、shim になります。`dart` の置き場とは別です（[08-tools.md](08-tools.md) の `flutter`）。 | 推定（PK-28、V-53） |

### 3.7 ツール自身が持つ、更新・切り替え・削除のコマンド

多くのツールは、自分自身を更新したり、使うバージョンを切り替えたりするコマンドを持っています。anyver の下での扱いを、次の 3 つに分けます。扱いをフェーズ 5 で決めるものは、「未決」と書きます。利用者向けの説明書に、この節の内容を載せます（[11-decisions.md](11-decisions.md) の DEC-58）。

| 扱い | 意味 |
|---|---|
| そのまま使える | anyver の管理と両立します。 |
| anyver が向きを直す | そのまま実行すると食い違うので、anyver が、正しい場所に働くようにしてあります。利用者は、普通に実行します。 |
| 使わない | anyver の下では効かない、anyver の記録と食い違う状態になる、またはルートの外を変更します。代わりの方法を使います。 |
| 未決 | 扱いを、フェーズ 5 で、実機で確かめて決めます（検証項目の番号を示します）。決まるまでは、「代わりの方法」の欄に従います。 |

各表の列は、次のとおりです。

- 「代わりの方法」: 「使わない」と「未決」のコマンドの代わりに使う方法です。ほかの扱いのコマンドでは、補足を書きます。
- 「実行してしまった場合」: 「使わない」と「未決」のコマンドを実行した後の戻し方です。「—」は、何もしなくてよいことを示します。

**Node.js とその周辺**

| コマンド | anyver の下での動き | 扱い | 代わりの方法 | 実行してしまった場合 | 区分 |
|---|---|---|---|---|---|
| `npm install -g npm@<バージョン>` | 有効な Node.js に同梱の npm だけが更新されます（[08-tools.md](08-tools.md) の `node`）。 | anyver が向きを直す | — | 見分けられない形で実行して、共有フォルダーに npm が入った場合は、`npm uninstall -g npm` で取り除き、通常の形でやり直す（`doctor` の D-24）。 | 仕様。仕組みは実機で確認。実際の更新は要検証（V-30、V-43、PK-20） |
| `npm update -g`、`npm update -g npm` | 共有フォルダーのパッケージだけが更新されます。npm 自体は変わりません。 | そのまま使える | npm 自体は、上のコマンドで更新する。 | — | 確認済み [218] |
| `npm install -g node` | 第三者が公開しているパッケージが入り、共有フォルダーに `node` という名前のファイルができます。anyver は、Node.js のインストール先の `node`（ツール本体のコマンド）を使い続けます（R4）。 | 使わない | `anyver use node <バージョン>` | `npm uninstall -g node` で取り除く。 | 確認済み（パッケージの内容）[221] |
| `npm install -g corepack` | 共有フォルダーに、`corepack`、`yarn`、`yarnpkg`、`pnpm`、`pnpx` のコマンドが入り、shim になります。ただし、同じ名前のツール本体のコマンドがある場合は、そちらが使われます（ツール `pnpm` を入れてある場合の `pnpm` と `pnpx`、Node.js 24 以前が有効なフォルダーでの `corepack`）。`doctor` の D-24 が知らせますが、取り除く必要はありません。`yarn` と `pnpm` は、プロジェクトの `packageManager` に書かれた版を、ダウンロードして実行します。ダウンロードしたものは、ルート内（`COREPACK_HOME`）に入ります。 | そのまま使える | — | — | 確認済み（パッケージの内容と corepack の動き）[223][298]。anyver での結果は推定（V-44、PK-23） |
| `corepack enable` | PATH で最初に見つかった `corepack` のあるフォルダーに、`yarn` や `pnpm` の起動用のファイルを書きます。anyver では、shims フォルダーになる見込みです。anyver は、shim の更新のときに、これらを取り除きます。 | 使わない | `npm install -g corepack` を実行する。`yarn` と `pnpm` のコマンドは、それだけで使える（[08-tools.md](08-tools.md) の `node`）。 | 何もしなくてよい（次の shim の更新で取り除かれる）。すぐに取り除くには、`anyver reshim` を実行する（`doctor` の D-25）。取り除かれた後に `yarn` が見つからない場合は、`npm install -g corepack` を実行する。 | 確認済み（corepack の動き）[222]。anyver での結果は推定（V-44、PK-23） |
| `npm install -g yarn` | yarn 1.x が、共有フォルダーに入ります。corepack が入っている場合は、同じ名前の起動用のファイルが既にあるので、エラーになる見込みです。 | そのまま使える | プロジェクトが `packageManager` で版を指定している場合は、corepack を使う。 | — | 確認済み [298]。エラーになることは推定 [219] |
| `yarn set version` | プロジェクトの中のファイルだけを書き換えます。 | そのまま使える | — | — | 確認済み [227] |
| `yarn global add`（yarn 1.x） | コマンドが、npm のグローバルの置き場の下の `bin` に入ります。Windows では、共有フォルダーと違う場所なので、shim になりません。 | 使わない | `npm install -g <パッケージ>` | `yarn global remove <パッケージ>` で取り除く。 | 実機で確認（置き場の決まり方）[305]。anyver での結果は推定 |
| `npm install -g pnpm` | 共有フォルダーに入ります。npm 12 は、インストール用のスクリプトを実行しないので、pnpm 12 は、起動のたびに Node.js を経由します。pnpm の置き場は、pnpm の既定の場所（ルートの外）になります。ツール `pnpm` が入っていれば、そちらが使われます（R4）。 | 使わない | `anyver use pnpm`。ツール `pnpm` に対応する前（フェーズ 3 より前の版の anyver）は、corepack の `pnpm`（`npm install -g corepack`）を使う。 | `npm uninstall -g pnpm` で取り除く（`doctor` の D-24）。 | 確認済み [299][303]。anyver での結果は推定（PK-29） |
| `pnpm self-update` | 新しい pnpm を、`PNPM_HOME` の下に入れます。使われるのは、ツール本体の `pnpm` のままです（R4）。 | 使わない | `anyver use pnpm <バージョン>` | 入った pnpm は、使われない（`doctor` の D-24 が知らせる）。取り除き方は、V-59 で決める。 | 確認済み（pnpm の動き）[225][299]。anyver での結果は要検証（V-59） |
| `pnpm setup` | shim 経由で実行すると、ルート内のフォルダー（`<ルート>\data\pnpm`）が、ユーザー環境変数の `PNPM_HOME` に登録され、その下の `bin` が、ユーザー PATH の先頭に加わる見込みです。その後の `pnpm` は、shim を通らなくなります。ルートを削除した後も、これらが残ります。 | 使わない | —（anyver の pnpm には、要らない。`pnpm add -g` は、下の行の方法で実行する） | ユーザー環境変数から、`PNPM_HOME` と、PATH の先頭に加わった項目（`%PNPM_HOME%\bin`）を、手で取り除く。続けて、`anyver setup` を実行する。`<ルート>\data\pnpm` の下にできたものの取り除き方は、V-59 で決める。`doctor` の D-20 が、`PNPM_HOME` を知らせる。 | 確認済み（pnpm の動き）[224][299]。anyver での結果は要検証（V-59） |
| `pnpm add -g`、`pnpm remove -g`、`pnpm update -g` など、グローバルのパッケージを扱うコマンド | shim 経由では、エラーになります。pnpm が、グローバルのコマンドの置き場が PATH にあることを確かめるためです。エラーは `pnpm setup` を案内しますが、従いません。 | 使わない | `anyver exec -- pnpm add -g <パッケージ>` のように、`anyver exec` を介して実行する。入れたコマンドは、`exec` の終了時に、shim になる。コマンドを入れるだけなら、`npm install -g <パッケージ>` でもよい。 | —（何も変わっていない） | 確認済み（`pnpm add -g` の検査）[299]。検査の対象になるコマンドの範囲と、`exec` 経由で通ることは、要検証（V-58） |
| プロジェクトの `packageManager` に従う、pnpm の版の切り替え | pnpm が、指定された版を取得して、そちらを実行します。取得したものは、pnpm のストアに入ります。 | そのまま使える | 止める場合は、`config.toml` で指定する（[13-tool-setup.md](13-tool-setup.md) の 6.7 節）。 | — | 確認済み [299][300]。anyver での結果は要検証（V-58） |
| プロジェクトの `devEngines.runtime` に従う、pnpm による Node.js の導入 | `pnpm install` が、指定された Node.js を取得します。pnpm が実行するスクリプトでは、その Node.js が使われます。anyver の `node` とは、別のものです（7.2 節）。 | そのまま使える | 止める場合は、`config.toml` で指定する（[13-tool-setup.md](13-tool-setup.md) の 6.7 節）。 | — | 確認済み（文書）[300]。anyver での結果は要検証（V-58） |
| `pnpm runtime set node ...`（以前の `pnpm env use`） | pnpm が、自分の管理下に Node.js を入れます。anyver の `node` とは、別のものになります。 | 使わない | `anyver use node <バージョン>` | pnpm が入れた Node.js を、pnpm のコマンドで取り除く（pnpm の文書に従う）。 | 確認済み（文書）[226] |

**Python**

| コマンド | anyver の下での動き | 扱い | 代わりの方法 | 実行してしまった場合 | 区分 |
|---|---|---|---|---|---|
| `pip install --upgrade pip`、`python -m pip install --upgrade pip` | その Python のバージョンの pip だけが更新されます。Windows では、`pip.exe` から pip 自身を更新しようとするとエラーになりますが、anyver の `pip` は `python -m pip` として起動するので、エラーになりません。 | そのまま使える | — | — | 確認済み（pip の条件）[228]。anyver 側は仕様（PK-24） |

**Go**

| コマンド | anyver の下での動き | 扱い | 代わりの方法 | 実行してしまった場合 | 区分 |
|---|---|---|---|---|---|
| `go.mod` の `go` 行が新しいときの自動の切り替え、`go get go@<バージョン>` | 自動では切り替わらず、エラーで止まります（`GOTOOLCHAIN=local`）。 | 使わない | `anyver use -l go <バージョン>` で合わせる。 | —（何も変わっていない） | 確認済み [231] |
| `go install golang.org/dl/go<バージョン>@latest`、`go<バージョン> download` | `%USERPROFILE%\sdk` に、別の Go が入ります。場所は変えられません。 | 使わない | `anyver use go <バージョン>` | `%USERPROFILE%\sdk` の下に入ったフォルダーを削除する。共有フォルダーに入った `go<バージョン>` のコマンドも削除し、`anyver reshim` を実行する。anyver の Go の入れ直しは要らない。 | 確認済み [245] |

**Rust**

| コマンド | anyver の下での動き | 扱い | 代わりの方法 | 実行してしまった場合 | 区分 |
|---|---|---|---|---|---|
| `rustup component add`、`rustup target add` | その場所で有効なバージョンに、追加されます。 | そのまま使える | — | — | 推定（PK-17） |
| `rustup default`、`rustup override set` | 成功しますが、効きません。anyver が設定する `RUSTUP_TOOLCHAIN` が優先されます。プロジェクトの `rust-toolchain.toml` も、同じ理由で使われません。指定したツールチェーンが、anyver の記録にないまま入ることがあります。 | 使わない | `anyver use rust <バージョン>` | 動きは変わらないので、通常は何もしなくてよい。記録にないツールチェーンが入った場合は、`rustup toolchain install` の行と同じ。 | 確認済み [8][232] |
| `rustup toolchain install` | anyver の記録にないツールチェーンが入ります。 | 使わない | `anyver use rust <バージョン>` | `anyver uninstall rust --all` の後に、`anyver use rust <バージョン>` で入れ直す。 | 確認済み [232] |
| `rustup update` | 何も変わりません（バージョン番号を最後まで指定して入れたツールチェーンは、対象外です。rustup 自身の更新は、anyver が無効にしてあります）。 | そのまま使える | 新しいバージョンは、`anyver use rust <バージョン>` で入れる。 | — | 確認済み [232][233] |
| `rustup self update` | rustup 自身が更新され、レジストリのアンインストール用のキーに値が書かれます。 | 使わない | 新しい rustup が必要な場合は、`anyver uninstall rust --all` の後に入れ直す（そのときの最新の rustup が入る）。 | Rust の入れ直しは要らない。レジストリの値は残る（[08-tools.md](08-tools.md) の 7 節「既知の残留」）。 | 確認済み [232] |
| `rustup self uninstall` | 確認の後、Rust のデータ（`<ルート>\data\rust`）をすべて削除します。anyver の記録と食い違います。 | 使わない | `anyver uninstall rust --all` | `anyver uninstall rust --all` で記録を片付けてから、`anyver use rust <バージョン>` で入れ直す。 | 確認済み [232] |

**.NET、Java、Gradle**

| コマンド | anyver の下での動き | 扱い | 代わりの方法 | 実行してしまった場合 | 区分 |
|---|---|---|---|---|---|
| `dotnet sdk check` | 状態を表示するだけです。 | そのまま使える | 新しいバージョンは、`anyver use dotnet <バージョン>` で入れる。 | — | 確認済み [237] |
| `dotnet workload install`、`dotnet workload update` | その SDK のインストール先に入ります（バージョンごと）。 | そのまま使える | — | — | 確認済み（間接的な記載）[237]。anyver での結果は推定（試験は行わない。受け入れ基準に含めない） |
| `dotnetup`（SDK の導入と更新を行う、別のツール） | ユーザーフォルダーに SDK を入れ、シェルの設定を変更します。 | 使わない（anyver の `dotnet` と併用しない） | `anyver use dotnet <バージョン>` | `dotnetup` が入れた SDK と、シェルの設定の変更を、`dotnetup` の文書に従って取り除く。 | 確認済み [239] |
| Gradle のラッパー（`gradlew`） | プロジェクトが指定する Gradle を、自分でダウンロードして使います。Gradle は同梱しません（[08-tools.md](08-tools.md) の 8.1 節）。ダウンロード先は、ユーザーフォルダーです（[08-tools.md](08-tools.md) の 7 節「既知の残留」）。JDK は、`JAVA_HOME` があればそれを、なければ PATH の `java`（anyver の shim）を使います。 | そのまま使える | — | — | 確認済み [240][241] |

**Dart、Flutter、Android SDK、そのほか**

| コマンド | anyver の下での動き | 扱い | 代わりの方法 | 実行してしまった場合 | 区分 |
|---|---|---|---|---|---|
| `flutter upgrade`、`flutter channel`、`flutter downgrade` | SDK のフォルダーを、その場で別のバージョンに書き換えます。anyver の記録と食い違います。 | 使わない | `anyver use flutter <バージョン>` | `anyver uninstall flutter <バージョン>` の後に、`anyver use flutter <バージョン>` で入れ直す。 | 確認済み [234][235] |
| `dart pub global activate`、`flutter pub global activate` | ルート内の置き場に入り、shim になります（3.6 節）。 | そのまま使える | — | — | 推定（PK-28） |
| `dart install`（Dart 3.10 以降） | `DART_DATA_HOME` の下に入ります。既定の場所は、ユーザーフォルダーです。同梱のマニフェストは、`DART_DATA_HOME` を設定しません。入れた実行ファイルは、ルートの外に入り、shim になりません（[08-tools.md](08-tools.md) の `dart`）。ルート内に向けられるかどうかは、要検証（V-45）です。 | 使わない | shim にしたいコマンドは、`dart pub global activate` で入れる。 | 入れたコマンドは shim にならず、ユーザーフォルダーに残る（[08-tools.md](08-tools.md) の 7 節「既知の残留」）。 | 確認済み [243] |
| `sdkmanager --update` | 導入済みのパッケージを、すべて更新します。コマンドラインツール自身が対象になるかどうかは、要検証（V-17）です。対象になる場合は、anyver の記録と食い違います。 | 未決（V-17） | 決まるまでは、パッケージ名を指定して更新する。 | コマンドラインツール自身が更新された場合は、`anyver uninstall android-sdk <バージョン>` の後に、入れ直す。 | 確認済み（文書）[183][236] |
| Bazelisk | プロジェクトの `.bazelversion` に従って、Bazel を自分でダウンロードします。Bazel は同梱しません（[08-tools.md](08-tools.md) の 8.1 節）。ダウンロード先は、ユーザーフォルダーです（[08-tools.md](08-tools.md) の 8.2 節）。 | そのまま使える | — | — | 確認済み [242] |

**自分自身を更新するコマンドがないツール**

次のツールには、自分自身を更新したり、切り替えたりするコマンドがありません。新しいバージョンは、`anyver use <ツール> <バージョン>` で入れます。

| ツール | 区分 |
|---|---|
| Go | 確認済み [230] |
| .NET SDK | 確認済み [237] |
| Dart SDK | 確認済み [243][244] |
| JDK（Temurin） | 推定（公式の手順に、記載がありません） |
| CMake、Ninja、WinLibs | 推定（公式のコマンド一覧に、記載がありません） |
| `winlibs-llvm` に含まれる LLVM のコマンド（`clang`、`lld`、`lldb` など） | 要検証（V-50） |

**通知が案内するコマンド**

ツールが「新しいバージョンがあります」と表示して、コマンドを案内することがあります。

| ツール | 案内されるコマンド | 扱い | 補足 | 区分 |
|---|---|---|---|---|
| npm | `npm install -g npm@<バージョン>` | anyver が向きを直す | そのまま実行してよい。 | 確認済み [218] |
| pip | `<python のパス> -m pip install --upgrade pip` | そのまま使える | そのまま実行してよい。shim の下では、本物の `python.exe` のフルパスが表示される見込みです。その形で実行しても、`pip install --upgrade pip` と実行しても、同じ pip が更新されます。 | 確認済み [229]（表示は推定） |
| Flutter | `flutter upgrade` | 使わない | `anyver use flutter <バージョン>` を使う。同梱のマニフェストでは、通知を止めません（[08-tools.md](08-tools.md) の `flutter`）。ほかの方法で止められるかどうかは、要検証（V-45）。 | 確認済み [235] |
| pnpm | `pnpm self-update` | 使わない | `anyver use pnpm <バージョン>` を使う。同梱のマニフェストは、この通知を止めます（[08-tools.md](08-tools.md) の `pnpm`）。 | 確認済み [299] |

- **ルート内のインストール先やデータの中身が変わるコマンド**（`flutter upgrade`、`rustup toolchain install` など）を実行してしまった場合は、`anyver uninstall <ツール> <バージョン>` の後に、`anyver use <ツール> <バージョン>` で入れ直します。Rust と、状態が分からなくなった場合は、`anyver uninstall <ツール> --all` を使います。`--all` は、共有フォルダーのコマンドとキャッシュも削除するので、必要なものを入れ直します。そのほかのコマンドの戻し方は、表の「実行してしまった場合」の欄のとおりです。
- anyver は、これらのコマンドを禁止しません。shim に、引数を調べる処理を入れないためです（[01-requirements.md](01-requirements.md) の「守る原則」の 5）。npm だけは、Node.js に読み込ませるスクリプトで、正しい場所に働くようにしています。

### 3.8 anyver 以外の方法で入れた npm・yarn・pnpm との共存

anyver を入れる PC に、Node.js や、npm・yarn・pnpm が、別の方法で既に入っていることがあります。anyver を入れた後で、別の方法で入れることもあります。この節は、その場合に、どれが使われ、データがどこに置かれるかを示します。

**新しい仕組みは、設けません。** この節の内容は、2 節の規則と、shim の規則（[05-shim.md](05-shim.md) の 10 節）を当てはめた結果です（DEC-73）。どれが使われるかは、`anyver which <コマンド>` と `anyver doctor` で確かめられます。

#### どれが使われるか

| 場面 | 使われるもの | 根拠と、知らせる検査 |
|---|---|---|
| anyver のツール（`node`、`pnpm`）にバージョンを設定してあり、同じ名前のコマンドが、ユーザー PATH で、shims フォルダーより後ろにもある | anyver のもの。`setup` が、shims フォルダーを、ユーザー PATH の先頭に置くためです。 | [06](06-shell-integration.md) の 3 節 |
| 同じ名前のコマンドが、ユーザー PATH で、shims フォルダーより前にある（anyver を入れた後で、pnpm の公式のスクリプトを実行した場合や、外の pnpm で `pnpm setup` を実行した場合。pnpm は、自分のフォルダーを、ユーザー PATH の先頭に加えます。確認済み [299]。anyver の pnpm で `pnpm setup` を実行した場合は、ルート内のフォルダーが加わるので、この行ではなく、3.7 節の `pnpm setup` の行に当たります） | プロファイルのブロックを加えていないシェルと、スタートメニューなどから起動したプログラムでは、外のもの。`anyver setup` をもう一度実行すると、shims フォルダーが先頭に戻り、anyver のものが使われます。 | [06](06-shell-integration.md) の 2.3 節。`doctor` の D-18 |
| 同じ名前のコマンドが、システム PATH にある（Node.js の公式のインストーラーで入れた `node` と `npm`、yarn 1.x のインストーラーで入れた `yarn` など。Windows） | プロファイルのブロックを加えていないシェルと、スタートメニューなどから起動したプログラムでは、システム PATH のもの。Windows は、システム PATH を、ユーザー PATH より先に並べるためです。ブロックを加えたシェルでは、anyver のもの。 | `setup` が、ブロックを加えることを提案します（[06](06-shell-integration.md) の 2.5 節）。`doctor` の D-18 |
| anyver のツールに、バージョンを設定していない（`anyver use pnpm` を実行していない、など） | PATH で次に見つかるもの（素通し）。なければ、エラーです。ツール `pnpm` を入れてあると、corepack や npm が共有フォルダーに置いた `pnpm` は、設定のないフォルダーでも、使われません。ツール `pnpm` は、PC 全体に設定しておきます（オプションなしの `anyver use pnpm`）。 | [05](05-shim.md) の 5 節と 10.3 節 |
| `npm install -g` で入れたコマンド（`yarn`、`corepack` など）と同じ名前のコマンドが、PC に既にある | 既にあるもの。anyver は、shim を作りません。 | R4。`doctor` の D-19 |
| ツール `pnpm` と、`npm install -g pnpm` や corepack で入れた pnpm の、両方がある | ツール `pnpm`。 | R4。`doctor` の D-24 |
| `anyver exec` と `anyver env` の下で、ツール本体のコマンドと同じ名前のコマンドが、別のツールの共有フォルダーにある | インストール先に実行ファイルがあるコマンド（`pnpm`、`node` など）は、ツール本体のコマンド。shim 経由と同じです。`exec` と `env` は、全ツールのインストール先のフォルダーを、共有フォルダーより前に並べます。`launch` だけで定義した別名（`pnpx` など）は、共有フォルダーのものが、先に見つかります。`exec` と `env` の下では、別名ではなく、`pnpm dlx` を使います。 | [04](04-cli.md) の `exec`（DEC-74） |
| ほかのバージョン管理ツール（nvm、Volta、fnm、proto、mise など）が、PATH にある | PATH の順で決まります。 | [06](06-shell-integration.md) の 10.4 節。`doctor` の D-15 |

#### データの置き場

anyver は、置き場を向ける環境変数を、shim が起動したプロセスにだけ設定します（[07-manifest.md](07-manifest.md) の 4.7 節）。PC 全体の環境変数は、変えません。したがって、データの置き場は、どの経路で起動したかで決まります。

| 起動のしかた | npm のグローバルの置き場とキャッシュ | yarn 2 以降の共有のキャッシュ | pnpm のストアとキャッシュ |
|---|---|---|---|
| anyver の shim から起動した、npm、yarn、corepack | ルート内 | ルート内 | — |
| anyver の shim から起動した、ツール `pnpm` | — | — | ルート内（ルートと別のドライブにあるプロジェクトのストアは、そのドライブの `.pnpm-store`） |
| anyver の shim から起動した、`npm install -g pnpm` や corepack で入れた pnpm | — | — | pnpm の既定の場所（ルートの外） |
| anyver を通らずに起動した、外の npm・yarn・pnpm | それぞれの既定の場所（ルートの外） | それぞれの既定の場所 | それぞれの既定の場所 |
| anyver の `node` や `npm` が起動したプロセスの中から呼ばれた、外の npm・yarn | ルート内（環境変数を引き継ぐため） | ルート内 | — |
| anyver の `node` や `npm` が起動したプロセスの中から呼ばれた、外の pnpm | — | — | pnpm の既定の場所（`node` のマニフェストは、pnpm の変数を設定しません） |

- **置き場が分かれても、キャッシュは壊れない見込みです**（推定）。npm のキャッシュ、yarn のキャッシュ、pnpm のストアは、内容のハッシュと、形式の版ごとのフォルダーで管理されています（pnpm のストアは `v11` などの版別のフォルダー、yarn 1.x のキャッシュは `v6`。確認済み [299][305]）。置き場が 2 か所に分かれた場合に起こるのは、同じパッケージを、それぞれの場所にダウンロードすることです。
- **anyver のフォルダーを削除したときに消えるのは、ルート内に置かれたものだけです。** 外のツールが既定の場所に置いたものは、そのツールのデータなので、残ります。anyver のツールが、ルートの外に残すものは、[08-tools.md](08-tools.md) の 7 節「既知の残留」にあります。
- pnpm の変数を、`node` のマニフェストに書かないのは、外の pnpm と置き場が食い違うのを避けるためです。pnpm は、プロジェクトの `node_modules` に、ストアの場所を記録します。同じ pnpm が、起動の経路によって違うストアを使うと、下の表の 1 行目と同じことが起こります（DEC-72）。

#### 注意が要る組み合わせ

| 組み合わせ | 起こること | 対処 | 区分 |
|---|---|---|---|
| 同じプロジェクトで、ツール `pnpm` と、外の pnpm を、交互に使う（ルートと同じドライブにあるプロジェクト） | ストアの場所が変わるので、`pnpm install` が、`node_modules` を作り直します（pnpm 12 は、警告を表示して作り直します。11 以前は、確認を求めます）。`pnpm add` などは、`ERR_PNPM_UNEXPECTED_STORE` のエラーになります。 | どちらか一方だけを使う。エラーになった場合は、`pnpm install` を実行する。ルートとも、外の pnpm のホームとも、別のドライブにあるプロジェクトでは、どちらの pnpm も、そのドライブの `.pnpm-store` を使うので、起こらない。 | 確認済み（pnpm の動き）[299][302]。anyver での結果は要検証（V-57） |
| ユーザー環境変数に `PNPM_HOME` がある（`pnpm setup` や、pnpm の公式のスクリプトを実行した PC） | ツール `pnpm` は、shim が上書きした値（ルート内）を使います（R5）。外の pnpm は、ユーザー環境変数の値を使います。交互に使うと、上の行と同じことが起こります。 | 同上。`doctor` の D-20 が、この変数を知らせる。 | 仕様（R5） |
| 外の yarn（2 以降）を、直接起動する場合と、anyver の `node` や `npm` が起動したプロセスの中から呼ぶ場合がある | キャッシュの場所が変わります（後者は、ルート内）。PnP を使うプロジェクトでは、`.pnp.cjs` に書かれた、キャッシュへのパスも、書き換わる見込みです。 | yarn を、anyver の下で入れたもの（corepack）にそろえる。または、`config.toml` で `YARN_GLOBAL_FOLDER` を取り除く（[13-tool-setup.md](13-tool-setup.md) の 6.7 節）。 | 実機で確認（キャッシュの場所が変わること）[306]。`.pnp.cjs` が書き換わることと、anyver での結果は、推定 |
| 外の npm を、anyver の `node` が起動したプロセスの中から呼ぶ | `npm install -g` の行き先とキャッシュが、anyver のものになります。入れたコマンドは、shim になります。 | 支障はない。 | 推定 |
| システム PATH に外の Node.js があり、プロファイルのブロックを加えていない | `npm install -g` で入れたコマンド（shim）の中から呼ばれる `node` が、外の Node.js になります。 | `setup` の提案に従って、ブロックを加える。 | 仕様（[06](06-shell-integration.md) の 2.5 節） |
| anyver を入れた後で、pnpm の公式のスクリプトを実行する | ユーザー環境変数（`PNPM_HOME` と PATH）が変わり、ユーザーフォルダーに pnpm が入ります（Windows は `%LOCALAPPDATA%\pnpm`）。pnpm は、自分のフォルダーを、ユーザー PATH の先頭に加えます。新しいターミナルでは、外の pnpm が、anyver の shim より先に見つかります。 | ツール `pnpm` を使う場合は、`anyver setup` をもう一度実行する（shims フォルダーが、先頭に戻る）。外の pnpm が要らない場合は、pnpm の文書の手順で取り除く（フォルダーの削除と、ユーザー環境変数の 2 項目）。`doctor` の D-18 が知らせる。 | 確認済み（スクリプトの動き）[299][300]。anyver での結果は要検証（V-57） |

- 外で入れたものを、anyver が取り除いたり、設定を書き換えたりすることはありません（[01-requirements.md](01-requirements.md) の「守る原則」の 7）。
- 初めて使う人には、Node.js は `anyver use node`、pnpm は `anyver use pnpm`、yarn は `npm install -g corepack` で入れ、別の方法と混ぜないことを勧めます。説明書に、この 3 行を載せます。

## 4. VS Code

### 4.1 VS Code の中の環境

VS Code（Windows）では、場所によって、ツールを探すときの PATH の成り立ちが違います。

| 場所 | 環境の元 | シェルのプロファイル | 区分 |
|---|---|---|---|
| 統合ターミナル（PowerShell 7、Windows PowerShell 5.1） | VS Code が最初に起動されたときの環境 | 読みます。ブロックを加えてある場合（`anyver setup --profile`）は、shims が PATH 全体の先頭になります。 | 確認済み [105][106] |
| 統合ターミナル（Git Bash） | 同上 | ログイン用のファイル（`~/.bash_profile` など）を読みます。`~/.bashrc` は、ログイン用のファイルが読み込んでいる場合に読まれます。 | 確認済み [105][107] |
| 統合ターミナル（cmd） | 同上 | ありません。cmd が起動時に実行できる仕組みは、レジストリの AutoRun だけです。anyver は、AutoRun を使いません。 | 確認済み [44] |
| 拡張機能（言語サーバー、リンター、テストの実行など） | ウィンドウの環境。Windows では、シェルを経由しません。 | 読みません。 | 確認済み [102] |
| タスク（種類が `shell`） | ウィンドウの環境から、既定のシェルを起動してコマンドを渡します。 | PowerShell の場合は読みます（`-NoProfile` は付きません）。 | 確認済み [108] |
| タスク（種類が `process`） | ウィンドウの環境から、実行ファイルを直接起動します。 | 読みません。 | 確認済み [108] |
| デバッグ（`console` が `integratedTerminal`） | 統合ターミナルと同じです。 | 読みます。 | 推定 |
| デバッグ（`console` が `internalConsole`） | 拡張機能と同じです。 | 読みません。 | 推定 |

プロファイルを読まない場所では、VS Code の起動のしかたで PATH が決まります。

| VS Code の起動のしかた | PATH の順序 | 結果 |
|---|---|---|
| スタートメニュー、タスクバー、エクスプローラー | システム PATH、ユーザー PATH の順 | shims はユーザー PATH にあるので見つかります。ただし、システム PATH に同名のツールがあれば、そちらが先に使われます。 |
| pwsh から `code .`（VS Code が 1 つも起動していない状態で） | pwsh の PATH をそのまま引き継ぐ | ブロックを加えてある pwsh であれば、shims が PATH 全体の先頭です。 |
| pwsh から `code .`（VS Code が既に起動している状態で） | 先に起動していた VS Code の環境を引き継ぐ、と公式の文書にあります。 | 起動のしかたに頼れません。 |

- 2 番目と 3 番目の違いは、公式の文書の記載です（確認済み [103]）。ソースコード上は、新しく開いたウィンドウの拡張機能には起動元の環境が渡るようにも読めますが、ターミナルには渡りません（推定。要検証 V-28）。確実にするには、VS Code をすべて閉じてから起動します。
- **レジストリの PATH の変更は、起動中の VS Code に反映されません**（確認済み [104]）。`anyver setup` の後は、VS Code のウィンドウをすべて閉じて起動し直します。

### 4.2 勧める使い方

| 状況 | 方法 |
|---|---|
| 基本 | `anyver setup` を済ませ、VS Code を起動し直します。追加の設定は不要です。システム PATH に同名のツールがなければ、ターミナル、タスク、デバッグ、拡張機能のどこからも、ユーザー PATH の shims が見つかります。 |
| システム PATH に同名のツールがある | ターミナル、`shell` のタスク、`integratedTerminal` のデバッグでは、`anyver setup --profile` でブロックを加えると、shims が PATH 全体の先頭になります。拡張機能、`process` のタスク、`internalConsole` のデバッグには、ブロックが効きません。`anyver doctor` の D-18 が、該当するコマンドを表示します。ブロックが効かない場所での対処は、表の下に示します。 |
| 拡張機能が、環境変数や本物のフォルダーを必要とする（Java、.NET） | VS Code をすべて閉じ、プロジェクトのフォルダーで `anyver exec -- code .` を実行します。VS Code 全体に、本物のフォルダーを含む PATH と、`JAVA_HOME` や `DOTNET_ROOT` が渡ります。バージョンは、起動した時点のものに固定されます。または、拡張機能の設定にインストール先を指定します（4.5 節）。 |
| プロジェクトのバージョンを変えた | VS Code の「ウィンドウの再読み込み」を実行します。拡張機能は、ツールのバージョンや場所を、起動時に 1 回だけ調べるためです。`anyver exec -- code .` で起動している場合は、VS Code を閉じて起動し直します。 |

システム PATH に同名のツールがあり、ブロックが効かない場所（拡張機能、`process` のタスク、`internalConsole` のデバッグ）では、次のいずれかで対処します。

1. VS Code をすべて閉じ、ブロックを加えてある pwsh から `code .` で起動する。
2. システム PATH のツールを取り除く。
3. 拡張機能の設定に shim のパスを指定する（4.5 節）。

`anyver exec -- code .` で起動した場合の動きは、次のとおりです。

- `code` は、Windows ではバッチファイル（`code.cmd`）です。`exec` は、shim の素通しと同じ順で拡張子を補ってコマンドを探し、バッチファイルは [05-shim.md](05-shim.md) の 6.2 節の方法で起動します（[04-cli.md](04-cli.md) の `exec`。DEC-69）。
- VS Code と、拡張機能が起動するプロセスに、カレントフォルダーで有効な全ツールの環境変数が渡ります。`java` と `android-sdk` の両方が有効なフォルダーでも、`JAVA_HOME` は渡ります。値を設定する指定が、取り除く指定に優先するためです（DEC-68）。
- 本物のフォルダーが PATH に入るので、拡張機能が起動するツールは、shim を通らずに、本物が動きます（本物のフォルダーに実行ファイルがない `npm`、`pip` などは、shim を通ります）。`launch` で前に付ける引数（JDK 19 以降の `java` の UTF-8 の指定など）は、付きません（[08-tools.md](08-tools.md) の `java`）。
- コンソールの出力コードページの切り替えは、この VS Code の中では働きません（推定）。`exec` が切り替えるのは、`exec` を実行したコンソールだけで、期間も、`exec` が起動したコマンド（`code`）の実行中だけです（[04-cli.md](04-cli.md) の `exec`）。VS Code の統合ターミナルは、別のコンソールです。その中では、本物の `ninja` や `gcc` が shim を通らずに動くので、shim による切り替え（[05-shim.md](05-shim.md) の 6.4 節）も働きません。日本語が文字化けする場合は、そのターミナルで `chcp 65001` を実行します（[13-tool-setup.md](13-tool-setup.md) の 9.3 節）。

### 4.3 言語別の動き

| 拡張機能 | ツールの探し方 | shim のままで動くか | 必要な設定 | 区分 |
|---|---|---|---|---|
| Go（golang.go） | `go` は、設定 `go.alternateTools`、`go.goroot`、PATH の順に探します。見つけた `go` で `go env` を実行し、`GOPATH` などを取得します。`gopls` や `dlv` は、`GOBIN`、`GOPATH/bin` などから探し、なければ `go install` で入れます。 | 動く見込みです。`go env` が anyver の `GOPATH` を返すので、`gopls` は `<ルート>\data\go\gopath\bin` に入り、そこから起動されます。 | 不要です。`go.goroot` は設定しないでください。 | 確認済み（探し方）[112][113]。結果は推定（VC-05） |
| Python（ms-python.python） | PATH の `python.exe` を実行して、本物の場所（`sys.executable`）を調べます。ワークスペースの `.venv` も探します。レジストリに登録された Python も探しますが、anyver の Python は登録されていません。 | 動く見込みです。一覧には、shim が選んだ本物の Python が表示されます。デバッガーは、中継用の実行ファイルを挟む構成を想定して作られています。 | プロジェクトに `.venv` を作ることを勧めます。固定する場合は、`python.defaultInterpreterPath` に本物のパスを指定します。 | 確認済み（探し方、デバッガー）[109][110][111]。結果は推定（V-23、VC-06） |
| JavaScript／TypeScript（内蔵のデバッガー） | `runtimeExecutable` の既定は `node` で、PATH から探します。デバッガーとの接続は環境変数で行われます。 | 動く見込みです。shim は環境変数をそのまま渡します。`runtimeVersion` は nvm などの専用機能で、anyver には使えません。 | 不要です。 | 確認済み（探し方）[116][117]。結果は推定（VC-07） |
| Rust（rust-analyzer） | `cargo` と `rustc` を、環境変数 `CARGO`／`RUSTC`、PATH、`CARGO_HOME\bin`（既定は `%USERPROFILE%\.cargo\bin`）から探します。一部の処理は、`CARGO_HOME\bin` を先に見ます。 | `%USERPROFILE%\.cargo\bin` に別の rustup がなければ、PATH の shim が使われる見込みです。 | 既定の場所に別の rustup がある場合は、4.5 節の設定を行います。 | 確認済み（探し方）[114][115]。結果は要検証（V-25、VC-08） |
| Java（redhat.java） | JDK を、設定 `java.jdt.ls.java.home`、`JDK_HOME`、`JAVA_HOME`、PATH の順に探します。PATH の `java.exe` は、「JDK の `bin` フォルダーの中にある」ことを確かめたうえで採用されます。 | 動きません。shim は JDK のフォルダーの中にないので、JDK として認識されません。 | 4.5 節の設定を行うか、`anyver exec -- code .` で起動します。 | 確認済み [120][121]（VC-13） |
| C#（C# Dev Kit） | PATH の `dotnet` を使います。公式の文書に、「asdf や mise のようなツールで入れた SDK は、検出されないことがある」と書かれています。 | 分かりません。デバッガーが shim を挟んだ構成で動くかどうかは、要検証（V-26）です。 | `anyver exec -- code .` で起動することを勧めます。 | 確認済み（文書の記載）[118][119]。動作は要検証（V-26、VC-09） |
| C/C++（CMake Tools） | PATH のフォルダーを調べて、コンパイラーを探します。見つけたパスをそのまま記録します。 | 動く見込みです。shim のパスが記録され、ビルドは shim を通ります。パスに `mingw` を含むかどうかで MinGW と判定する処理は、shim には効きません。 | 大量にコンパイルする場合は、`anyver exec -- code .` で起動します。 | 確認済み（探し方）[122]。結果は推定（VC-15） |

- 言語サーバーなどをフルパスで直接起動する拡張機能があります（`gopls` など）。その場合も、言語サーバーが内部で呼ぶ `go` などは PATH から探されるので、shim を通ります。
- rust-analyzer は、標準ライブラリのソースがなければ、`rustup component add rust-src` を実行します（確認済み [115]）。`rustup` も shim なので、その場所で有効なバージョンに追加されます（3.5 節。PK-17）。
- `winlibs-llvm` の `clangd`、`clang-format`、`lldb` を、拡張機能から使う場合の動きは、要検証（V-50）です。

### 4.4 タスクとデバッグ

| 構成 | 動き |
|---|---|
| `tasks.json` の `"type": "shell"` | 既定のシェルのプロファイルが読まれるので、通常のターミナルと同じです。 |
| `tasks.json` の `"type": "process"` | ウィンドウの環境で、実行ファイルを直接起動します。システム PATH に同名のツールがなければ、shim が使われます。確実にするには、`"command"` に shim のフルパスを書くか、`"type": "shell"` にします。 |
| `launch.json` で `node`、`python` などを起動する | `"console": "integratedTerminal"` を指定すると、ターミナルと同じ環境で起動します。 |
| デバッガーに、実行ファイルそのものを渡す必要がある場合（ネイティブのデバッガーなど） | shim にアタッチしても、本物は調べられません。`anyver which <コマンド>` で得た本物のパスを指定します。 |
| ビルドした成果物をデバッグする（Go、Rust、C/C++） | デバッガーが起動するのは成果物であり、shim は関係しません。 |
| gnu の Rust の成果物をデバッグする | デバッグ情報が DWARF 形式なので、CodeLLDB の拡張機能、または gdb（WinLibs に含まれます）を使います。C/C++ の拡張機能の既定のデバッガーは msvc 用で、gnu の成果物には使えません。rust-analyzer の設定 `rust-analyzer.debug.engine` で、使うデバッガーを選びます（確認済み [145][146]。VC-14）。gdb を使う場合は、デバッガーのパスに `anyver which gdb` で得た本物のパスを指定します。 |
| MinGW でビルドした成果物を実行、またはデバッグする | C++ のランタイムなどを動的にリンクした実行ファイルは、WinLibs の `bin` にある DLL を必要とします。VS Code の環境には、そのフォルダーがありません。`-static` でリンクするか、`anyver exec -- code .` で起動した VS Code を使います（[13-tool-setup.md](13-tool-setup.md) の 3.6 節）。 |

タスクやデバッグ構成でバージョンを固定したい場合は、`anyver exec` を使います。

```json
{
  "label": "test (node 20)",
  "type": "shell",
  "command": "anyver exec node@20.18.1 -- npm test"
}
```

### 4.5 設定例

設定は、ワークスペースの `.vscode/settings.json` に書きます。パスは `anyver where <ツール>` で得られます。バージョンを変えたときは、書き直す必要があります。

```jsonc
{
  // Java: JDK の場所を教える
  "java.jdt.ls.java.home": "C:\\Users\\taro\\anyver\\installs\\java\\21.0.5+11",
  "java.configuration.runtimes": [
    { "name": "JavaSE-21", "path": "C:\\Users\\taro\\anyver\\installs\\java\\21.0.5+11", "default": true }
  ],

  // Python: 仮想環境を使わずに固定する場合
  "python.defaultInterpreterPath": "C:\\Users\\taro\\anyver\\installs\\python\\3.14.2\\python.exe",

  // Go: システム PATH に別の Go がある場合に、shim を使わせる
  "go.alternateTools": { "go": "C:\\Users\\taro\\anyver\\shims\\go.exe" },

  // Rust: %USERPROFILE%\.cargo\bin に別の rustup がある場合に、shim を使わせる
  "rust-analyzer.server.extraEnv": {
    "CARGO": "C:\\Users\\taro\\anyver\\shims\\cargo.exe",
    "RUSTC": "C:\\Users\\taro\\anyver\\shims\\rustc.exe"
  }
}
```

anyver が、これらの設定を自動で書き込むことはしません。

### 4.6 Remote（WSL、SSH、Dev Containers）

Remote では、拡張機能とターミナルが Linux 側で動きます。使われるのは、Linux 側に入れた anyver です。

| 接続先 | 拡張機能の環境 | ターミナル | 必要なこと | 区分 |
|---|---|---|---|---|
| SSH | サーバーが、既定のシェルを「対話的なログインシェル」として起動し、その環境を取得します。Ubuntu では `~/.profile`、そこから `~/.bashrc` の順に読まれます。 | シェルが `~/.bashrc` を読みます。 | `anyver setup` が `~/.bashrc` とログイン用のファイルに加えるブロックだけで足ります。 | 確認済み [123]。結果は推定（VC-11） |
| Dev Containers | 同上（`userEnvProbe` の既定が、対話的なログインシェル）。 | 同上。 | イメージの中で `anyver setup --yes` を実行するか、`devcontainer.json` の `remoteEnv` または Dockerfile の `ENV` で、shims を PATH に加えます。 | 確認済み [125]。結果は推定（VC-12） |
| WSL | サーバーの起動時には、シェルの起動ファイルが読まれません。拡張機能の環境にブロックが効くかどうかは、要検証（V-27）です。 | シェルが `~/.bashrc` を読みます。 | 拡張機能から shim が見つからない場合は、`~/.vscode-server/server-env-setup` に、shims を PATH に加える 1 行を書きます。 | 確認済み（文書の記載）[124]。結果は要検証（V-27、VC-10） |

- 環境を変えた後は、リモート側の VS Code のサーバーを再起動します（確認済み [123]）。
- Linux では、`anyver setup` が、`~/.bashrc` に加えて、ログイン用のファイルにも必ずブロックを加えます。ログイン用のファイルは、`~/.bash_profile`、`~/.bash_login`、`~/.profile` のうち、最初に見つかったものです。3 つともなければ、`~/.profile` を作ります（[06-shell-integration.md](06-shell-integration.md) の 4 節）。そのため、`~/.bash_profile` が `~/.bashrc` を読み込んでいない場合でも、ログインシェルでブロックが効きます。

## 5. パッケージ管理コマンドの試験

本物のツールを使う試験です。実際の配布元からインストールするので、CI では常時実行せず、各フェーズの完了時に実機で行います。合否は、[10-roadmap.md](10-roadmap.md) の各フェーズの受け入れ基準で扱います。

### 5.1 試験の前提と、表の読み方

- **フォルダー**: 次の 3 つを使います。X と Y は、対象のツールの、互いに違うバージョンです。
  - プロジェクト A: `.anyver` で、バージョン X を指定したフォルダー。
  - プロジェクト B: `.anyver` で、バージョン Y を指定したフォルダー。
  - フォルダー C: 設定のないフォルダー。そのフォルダーにも、親のフォルダーにも、`.anyver` がありません。
- **実行する場所**: 場所を書いていない試験は、プロジェクト A で行います。
- **グローバル設定**: 状態を書いていない試験は、対象のツールのグローバル設定が、あってもなくても構いません。
- **「入れた直後」**: コマンドを入れる操作（`npm install -g` など）が終了した後、anyver のコマンドも、同じツールのほかのコマンドも実行していない時点です。PK-01、PK-07、PK-16 などの「直後に、`anyver reshim` なしで動く」は、Linux でもそのまま確かめます（DEC-64）。
- **OS の欄**: 「Windows」の試験は、Windows だけで行います。「両方」の試験は、Windows ではフェーズの欄の時期に、Linux ではフェーズ 4 に行います。フェーズの欄が 5 の試験は、Windows と Linux の両方を、フェーズ 5 に行います。
- **パス**: 「両方」の試験のパスは、`/` で書きます。「Windows」の試験のパスは、`\` で書きます。
- **(1)(2) の番号**: 1 つの試験の中で、フェーズや OS が違う部分を分けるためのものです。ほかの資料は、「PK-20 の (9)」のように参照します。
- **`winlibs` を使う試験**: `winlibs` で行います。`winlibs-llvm` での確認は、[11-decisions.md](11-decisions.md) の V-50 で行います。

### 5.2 Node.js

| 番号 | 確認すること | OS | フェーズ |
|---|---|---|---|
| PK-01 | `npm install -g typescript` の直後に、`anyver reshim` なしで `tsc --version` が動く。入れたパッケージとコマンドは、`<ルート>/data/node/npm` の下にある。Node.js のインストール先と、ルートの外には、ファイルが作られていない。 | 両方 | 2a |
| PK-02 | Node.js のグローバル設定を X、プロジェクト B を Y にした状態で、PK-01 の `tsc` が、フォルダー C とプロジェクト B の両方で動く。 | 両方 | 2a |
| PK-03 | Node.js のグローバル設定がない状態で、プロジェクト A から、インストールスクリプト（`node` を呼ぶもの）を持つパッケージを `npx` で実行できる。スクリプトの中の `node` のバージョンが X である。行い方は、表の下に示す。 | 両方 | 2a |
| PK-04 | プロジェクトに TypeScript を入れ、別のバージョンをグローバルに入れた状態で、`npm run` から `node` を介して呼んだ `tsc` が、プロジェクトのバージョンを表示する。 | 両方 | 2a |
| PK-05 | `npm run` で動かした、終了しないスクリプトを Ctrl+C で止めたとき、PowerShell 7 で、anyver を使わない場合より確認の表示が増えない。 | Windows | 2a |
| PK-20 | npm 自体の更新が、有効な Node.js に同梱の npm だけに働く。確認する内容は、表の下の (1)〜(9)。 | 両方（(7) は Windows） | (1)〜(8) は 2a、(9) は 2b |
| PK-23 | yarn と corepack が、3.7 節のとおりに動く。確認する内容は、表の下の (1)〜(6)。 | 両方 | (1)(2)(3)(5)(6) は 2a、(4) は 2b |
| PK-29 | ツール `pnpm` が、[08-tools.md](08-tools.md) の `pnpm` のとおりに動く。確認する内容は、表の下の (1)〜(9)。 | 両方（(3) は Windows） | 3 |
| PK-30 | anyver 以外の方法で入れた pnpm があるときの動きが、3.8 節のとおりである。確認する内容は、表の下の (1)〜(4)。 | Windows | 3 |

**PK-03 の行い方**

- 試験用のパッケージは、自作で構いません。公開する必要はありません。次の条件を満たすものを使います。
  - `bin` に、コマンドを 1 つ持つ。
  - `scripts` の `postinstall` が、`node` を名前だけで呼ぶ（PATH から探させる）。呼ばれた `node` は、自分のバージョン（`process.version`）を、決まったファイルに書く。
- スクリプトが実行されたことと、そのときの `node` のバージョンを、書かれたファイルで確かめます。
- npm 12 以降は、依存パッケージのインストールスクリプトを、既定では実行しません（3.2 節の注意点）。npm 12 以降で行う場合は、npm の案内に従って、このパッケージのスクリプトの実行を許可してから行います。使った npm のバージョンと、許可の方法を、試験の記録に書きます。

**PK-20 の確認**

- (1) プロジェクト A（Node.js のバージョン X）で `npm install -g npm@<新しい版>` を実行すると、anyver の知らせが 1 行表示され、A での `npm --version` が新しい版になる。
- (2) プロジェクト B（バージョン Y）の `npm --version` は変わらない。共有フォルダー（`<ルート>/data/node/npm`）に、npm が入っていない。
- (3) `npm i -g npm`、`npm install --global npm@latest` でも、(1)(2) と同じ結果になる。
- (4) `npm update -g npm` は、何も変えない。
- (5) 続けて実行した `npm install -g typescript` は、共有フォルダーに入る。
- (6) `--prefix` を明示した場合は、指定した場所に入る。
- (7) Windows で、インストールした直後の Node.js のインストール先に、`npm.cmd` などの起動用のファイルがない。
- (8) 見分けられない形（`npm install -gf npm`）で実行した場合は、新しい npm が共有フォルダーに入る。
- (9) (8) の後、`anyver doctor` が D-24 を表示する。

**PK-23 の確認**

- (1) corepack を同梱しない Node.js（25 以降）で、`npm install -g corepack` を実行した直後に、`anyver reshim` なしで、`corepack --version` と `yarn --version` が動く。`corepack enable` は実行しない（V-44）。
- (2) `packageManager` に yarn 2 以降の特定の版を書いたプロジェクトで、`yarn --version` が、その版を表示する。corepack がダウンロードしたものは、`<ルート>/cache/node/corepack` の下にある。ユーザーフォルダーの下（Windows は `%LOCALAPPDATA%\node\corepack`）には、作られていない。
- (3) `corepack enable` を実行し、起動用のファイルが書かれた場所を記録する（V-44）。shims フォルダーに書かれた場合は、続けて `anyver reshim` を実行すると、それらのファイルが `tmp` フォルダーへ移され、移したファイルの名前が表示される。その後も、`yarn --version` が動く（共有フォルダーのものが使われる）。
- (4) `corepack enable` の直後、`anyver reshim` を実行する前に `anyver doctor` を実行すると、D-25 が、書かれたファイルの名前を表示する。`anyver reshim` の後は、D-25 を表示しない。フェーズ 2b で、`corepack enable` をもう一度実行して確かめる。
- (5) (2) のプロジェクトで `yarn install` を実行した後、yarn の共有のキャッシュが `<ルート>/data/node/yarn` の下にある。ユーザーフォルダーの下（Windows は `%LOCALAPPDATA%\Yarn\Berry`）には、作られていない（V-60）。
- (6) `npm uninstall -g corepack` の後に `npm install -g yarn` で入れた yarn 1.x が、`packageManager` のないプロジェクトで動く。`packageManager` に yarn 2 以降が書かれたプロジェクトでは、yarn がエラーで止まる。yarn 1.x のキャッシュが作られた場所を記録する（[08-tools.md](08-tools.md) の 7 節。V-60）。
- (3) で、書かれた場所が shims フォルダーでなかった場合は、`anyver reshim` と (4) を行いません。結果に合わせて、3.7 節と、[08-tools.md](08-tools.md) の `node` を直します。
- corepack を同梱する Node.js（24 以前）でも、(1) と (3) を確かめます。そのとき、`corepack --version` が表示する版（同梱のものか、npm で入れたものか）と、`anyver doctor` の D-24 の表示を、記録します。
- 試験に使う Node.js は、入れる corepack が対応しているバージョンにします（[08-tools.md](08-tools.md) の `node`）。

**PK-29 の確認**

- (1) `anyver use pnpm` の後、`pnpm --version` が、入れた版を表示する。`pn --version` が同じ版を表示し、`pnpx` と `pnx` が、`pnpm dlx` と同じに動く（V-56）。
- (2) ルートと同じドライブにあるプロジェクトで `pnpm install` を実行すると、ストアが `<ルート>/data/pnpm/store` に、キャッシュが `<ルート>/cache/pnpm` に、状態が `<ルート>/data/pnpm/state` に作られる。ユーザーフォルダーの下（Windows は `%LOCALAPPDATA%` の `pnpm`、`pnpm-cache`、`pnpm-state`）には、これらが作られていない。ルートの外に作られたもの（ロック用のフォルダーなど）を記録し、[08-tools.md](08-tools.md) の 7 節を直す（V-56）。
- (3) ルートと別のドライブにあるプロジェクトで `pnpm install` を実行すると、ストアが、そのドライブの直下の `.pnpm-store` に作られる（Windows。ドライブが 2 つある PC で行う。V-57）。
- (4) `packageManager` に別の版の pnpm を書いたプロジェクトで、`pnpm --version` が、その版を表示する。取得されたものは、ストアの中にある。12 の別の版と、10 以前の版の、両方で確かめる。10 以前の版では、`pnpm install` の後に、キャッシュと状態が作られた場所を記録する（V-58）。
- (5) shim 経由の `pnpm add -g <パッケージ>` が、エラーで終了する。`anyver exec -- pnpm add -g <パッケージ>` は成功し、その直後に、入れたコマンドが、`anyver reshim` なしで動く。`anyver exec -- pnpm remove -g <パッケージ>` の直後には、そのコマンドの shim が、なくなっている。corepack を入れてある状態（共有フォルダーに `pnpm` がある状態）でも、`anyver exec -- pnpm --version` が、ツール `pnpm` の版を表示する。その状態での `anyver exec -- pnpx` の結果（どの `pnpx` が動くか）を、記録する（V-58。DEC-74）。
- (6) `pnpm run` で実行したスクリプトの中の `node` が、そのフォルダーの `node` の設定のバージョンである。
- (7) `npm install -g pnpm` を実行した後も、`pnpm --version` は、ツール `pnpm` の版を表示する。`anyver doctor` が D-24 を表示する。
- (8) 最新でない版の pnpm を入れて `pnpm install` を実行しても、pnpm の更新の通知が表示されない。
- (9) `anyver uninstall pnpm --all` の後、`<ルート>/data/pnpm` と `<ルート>/cache/pnpm` が残らない。

**PK-30 の確認**

- 準備として、pnpm の公式のスクリプトで、外の pnpm を入れます。ユーザー環境変数が変わるので、試験用の PC か、仮想マシンで行います。
- (1) ツール `pnpm` にバージョンを設定してある状態で、外の pnpm を入れた直後の、新しいターミナルでは、外の pnpm が使われる（pnpm が、自分のフォルダーを、ユーザー PATH の先頭に加えるため）。`anyver doctor` の D-18 が、これを知らせる。`anyver setup --yes` を実行した後の、新しいターミナルでは、ツール `pnpm` が使われる。`anyver unuse pnpm` で設定を外すと、外の pnpm が使われる。
- (2) `anyver doctor` の D-20 が、ユーザー環境変数の `PNPM_HOME` を表示する。
- (3) ルートと同じドライブにあるプロジェクトで、ツール `pnpm` で `pnpm install` を実行した後に、外の pnpm で `pnpm install` を実行したときの動き（`node_modules` の作り直しと、表示される文）を記録する（V-57）。
- (4) 外の pnpm だけを使う状態（(1) で設定を外した状態）で、anyver の `node` が起動したスクリプトの中から呼んだ pnpm と、直接起動した pnpm が、同じストアを使う。

### 5.3 Python

| 番号 | 確認すること | OS | フェーズ |
|---|---|---|---|
| PK-06 | Python を入れた直後に、`pip --version` と `python -m pip --version` が動く。 | 両方 | 2a |
| PK-07 | `pip install black` の直後に、`anyver reshim` なしで `black --version` が動く。 | 両方 | 2a |
| PK-08 | Python のグローバル設定を X、プロジェクト B を Y にし、X にだけ `black` を入れた状態で、プロジェクト B の `black` が E3 のエラーになる。PATH 上に、別の `black` がない状態で行う。 | 両方 | 2a |
| PK-09 | `python -m venv .venv` で作った仮想環境の `pyvenv.cfg` の `home` が、本物の Python のフォルダーである。 | 両方 | 2a |
| PK-10 | 仮想環境を有効にしたシェルから起動した、入れ子のシェルとツールで、`python -c "import sys; print(sys.prefix)"` が仮想環境を表示する。行い方は、表の下に示す。 | 両方 | 2a |
| PK-19 | `python -c "import tkinter; r = tkinter.Tk(); r.update(); r.destroy()"` が、エラーなく終了する。Windows では、Tcl/Tk 8.6 を使うバージョン（3.11 系など）と、9.0 を使うバージョン（3.14.7 以降）の両方で確かめる。仮想環境の中でも確かめる。Linux では、表示先がある環境で確かめる。 | 両方 | 2a（Windows）、4（Linux） |
| PK-24 | `pip install --upgrade pip` が、anyver の `pip` からそのまま通り、その Python のバージョンの pip だけが更新される。更新の後も、`pip` が動く。 | Windows | 2a |

**PK-10 の行い方**

- Windows: PowerShell 7 で仮想環境を有効にし、そこから入れ子の `pwsh`、`cmd`、Git Bash を起動して、それぞれで確かめます。次の 2 つの状態で行います。
  - ブロックを加えていない状態（`anyver setup` の既定）。
  - `anyver setup --profile` でブロックを加え、ブロックを読み込んだ PowerShell 7 で仮想環境を有効にした状態。
- Linux: bash で仮想環境を有効にし、そこから入れ子の `bash` を起動して確かめます。
- どちらの OS でも、shim 経由で起動した `node` の中から `python` を呼んだ場合に、同じ結果になることを確かめます。

### 5.4 Go

| 番号 | 確認すること | OS | フェーズ |
|---|---|---|---|
| PK-11 | 環境変数 `GOBIN` と `GOROOT` に無関係なフォルダーを設定した状態で、`go install` したコマンドが `<ルート>/data/go/gopath/bin` に入り、`go version` が正しく動く。 | 両方 | 1 |
| PK-12 | Go のバージョン X で `go install` したコマンドが、バージョン Y を指定したプロジェクト B でも動く。フェーズ 1 では、`go install` の後に `anyver reshim` を実行してから確かめる。フェーズ 2a と、Linux では、`anyver reshim` なしで確かめる。 | 両方 | 1、2a |
| PK-13 | `winlibs` をプロジェクト A にだけ設定した状態で、cgo を使う依存パッケージを含むビルドが、プロジェクト A で成功する。グローバル設定には、MinGW のツールを入れない。 | Windows | 3 |

### 5.5 Rust

PK-21 と PK-22 は、ホストが `x86_64-pc-windows-gnu` の Rust（Windows の既定）で行います。

| 番号 | 確認すること | OS | フェーズ |
|---|---|---|---|
| PK-15 | 依存クレートのあるプロジェクトを `cargo build` でビルドできる。プロジェクト A と B で、それぞれのバージョンの `rustc` が使われる（`cargo build -v` の出力で確認する）。 | 両方 | 3 |
| PK-16 | `cargo install` したコマンドが、入れた直後に、`anyver reshim` なしで動く。 | 両方 | 3 |
| PK-17 | プロジェクト A で `rustup component add rust-src` を実行すると、バージョン X のツールチェーンに追加される。 | 両方 | 3 |
| PK-21 | (1) MinGW のツールを入れていない状態で、Rust だけのプロジェクトをビルドして実行できる。(2) `<ルート>\data\rust\cargo\config.toml` が作られており、もう一度 Rust をインストールしても、編集した内容が保たれる。(3) `winlibs` をグローバル設定に入れた状態で、C のソースを含むクレートに依存するプロジェクトをビルドして実行できる。 | Windows | 3 |
| PK-22 | (1) `winlibs` をインストールしてあり、どこにも設定していない状態で、Rust のプロジェクトをビルドすると、リンクが失敗する。(2) そのとき、`anyver doctor` の D-22 が、原因と対処を表示する。(3) `anyver use winlibs <入れてあるバージョン>` の後は、ビルドが成功する。 | Windows | 3 |

### 5.6 .NET、Dart、Flutter

| 番号 | 確認すること | OS | フェーズ |
|---|---|---|---|
| PK-27 | (1) `dotnet tool install -g <ツール>` の直後に、`anyver reshim` なしで、入れたコマンドが動く。コマンドは、`<ルート>/data/dotnet/home/.dotnet/tools` に入っている。(2) ビルドした実行ファイルを、`anyver exec -- <実行ファイル>` で実行できる。直接実行した場合の結果を、[13-tool-setup.md](13-tool-setup.md) の 3.6 節に記録する。 | 両方 | 3 |
| PK-28 | (1) `dart pub global activate <パッケージ>` の直後に、`anyver reshim` なしで、入れたコマンドが動く。コマンドは、`<ルート>/data/dart/pub-cache/bin` に入っている。(2) `flutter pub global activate <パッケージ>` でも、同じことを、`<ルート>/data/flutter/pub-cache/bin` で確かめる。 | 両方 | 5 |

### 5.7 文字コード

| 番号 | 確認すること | OS | フェーズ |
|---|---|---|---|
| PK-25 | コードページ 932 のコンソールで、日本語の説明を含む `build.ninja` を `ninja` でビルドし、日本語のファイル名を含むエラーを `gcc` に出させる。どちらも正しく表示され、終了後に、コンソールの出力コードページが 932 に戻っている。`ninja` から `gcc` を呼んだ場合も、正しく表示される。 | Windows | 3 |
| PK-26 | (1) `python -c "print('日本語')"` の出力を、ファイルへ書かせる。内容が UTF-8 である。コードページ 932 のコンソールへの表示も、正しい。(2) `java` に存在しないクラス名を渡した場合の出力（JDK 21 と 25）を、ファイルへ書かせる。内容が UTF-8 である。コードページ 932 のコンソールへの表示も、正しい。 | Windows | (1) は 2a、(2) は 3 |

### 5.8 複数のツールに共通

| 番号 | 確認すること | OS | フェーズ |
|---|---|---|---|
| PK-14 | 環境変数 `GOROOT`、`GOPATH`、`GOBIN`、`GOMODCACHE`、`CARGO_HOME`、`RUSTUP_HOME` に、無関係なフォルダーを設定したシェルで、anyver の `go` と `cargo` が、anyver の置き場を使う。(1) `go`: `go env GOROOT` がインストール先を、`go env GOPATH` が `<ルート>/data/go/gopath` を表示する。依存パッケージのあるプロジェクトのビルドが成功し、設定したフォルダーに何も作られない。(2) `cargo`: 依存クレートのあるプロジェクトのビルドが成功し、クレートが `<ルート>/data/rust/cargo` の下に取得される。設定したフォルダーに何も作られない。 | 両方 | (1) は 1、(2) は 3 |
| PK-18 | (1) PC に既にあるコマンドと同じ名前のコマンドを含むパッケージをグローバルに入れても、既にあるコマンドが使われ続ける。(2) `anyver doctor` が、shim にしなかったコマンドを表示する（D-19）。 | 両方 | (1) は 2a、(2) は 2b |

- PK-14 は、置き場の全体（R5）を確かめます。PK-11 は、そのうち `go install` の行き先を確かめます。
- PK-18 の試験用のパッケージは、自作で構いません。`bin` のコマンド名を、PC に既にあるコマンドと同じにします。「PC に既にある」の調べ方は、[05-shim.md](05-shim.md) の 10 節にあります（Windows はレジストリのシステム PATH とユーザー PATH、Linux は PATH）。

## 6. VS Code の試験

実機で、手動で行います。VS Code は、試験の前にすべてのウィンドウを閉じ、スタートメニューから起動します（起動のしかたを指定している試験を除きます）。合否は、[10-roadmap.md](10-roadmap.md) の各フェーズの受け入れ基準で扱います。

- 6.1 節と 6.2 節の試験は、Windows の VS Code で行います。
- 6.3 節の試験は、Windows の VS Code から、Linux 側へ接続して行います。

### 6.1 ターミナル、タスク、起動のしかた

| 番号 | 確認すること | フェーズ |
|---|---|---|
| VC-01 | 統合ターミナル（PowerShell 7、Windows PowerShell 5.1、Git Bash、cmd）で、`.anyver` のバージョンが使われる。 | 2a |
| VC-02 | 統合ターミナルから起動した Claude Code と Codex が実行するコマンドで、`.anyver` のバージョンが使われる。 | 2a |
| VC-03 | `shell` と `process` のタスクから `node`、`python`、`go` を起動し、`.anyver` のバージョンが使われる（システム PATH に同名のツールがない状態で）。 | 2b |
| VC-04 | システム PATH に同名のツールがある状態で、`anyver doctor` の D-18 がそれを表示する。`anyver setup --profile` の後、統合ターミナルでは shim が使われる。ブロックを加えてある pwsh から起動し直した VS Code では、`process` のタスクでも shim が使われる。 | 2b |

### 6.2 言語の拡張機能とデバッグ

| 番号 | 確認すること | フェーズ |
|---|---|---|
| VC-05 | Go の拡張機能が shim の `go` を見つける。`gopls` と `dlv` が `<ルート>\data\go\gopath\bin` に入る。補完、テストの実行、ブレークポイントでの停止ができる。 | 2b |
| VC-06 | Python の拡張機能の一覧に、shim が選んだ本物の Python が表示される（V-23）。`.venv` を作って選択し、ターミナルを開くと仮想環境が有効になる。ブレークポイントでの停止ができる。 | 2b |
| VC-07 | 内蔵のデバッガーで、`node` のプログラムをブレークポイントで止められる。デバッグを停止すると、本物の `node` のプロセスが残らない。 | 2b |
| VC-08 | rust-analyzer が、エラーの表示と標準ライブラリへの移動を行える。プロジェクトのバージョンのツールチェーンが使われる（V-25）。 | 3 |
| VC-09 | C# の拡張機能で、ビルドとブレークポイントでの停止ができる。shim のままでできない場合は、`anyver exec -- code .` で起動した場合にできることを確かめる。結果を、この資料の 4.3 節に記録する（V-26）。 | 3 |
| VC-13 | Java の拡張機能が、4.5 節の設定、または `anyver exec -- code .` での起動によって、anyver の JDK を使う。 | 3 |
| VC-14 | gnu の Rust でビルドしたプログラムを、CodeLLDB の拡張機能でブレークポイントで止められる。 | 3 |
| VC-15 | CMake Tools の拡張機能が、shim の `gcc`（`winlibs`）をキットとして見つける。小さな C のプロジェクトを、構成してビルドできる。結果を、この資料の 4.3 節に記録する。 | 3 |

### 6.3 Remote

| 番号 | 確認すること | フェーズ |
|---|---|---|
| VC-10 | Remote - WSL で、ターミナルと拡張機能（Go または Python）から、Linux 側の shim が使われる（V-27）。 | 4 |
| VC-11 | Remote - SSH で、同じことができる。 | 4 |
| VC-12 | Dev Containers で、同じことができる。`devcontainer.json` の書き方を説明書に載せてある。 | 4 |

## 7. 既知の制限

パッケージ管理コマンドと VS Code に関わる制限を、対象ごとに示します。7.1 節から 7.4 節は、この資料が定義する制限です。7.5 節は、ほかの資料に定義がある制限の要点です。

### 7.1 VS Code

| 制限 | 説明 | 対処 |
|---|---|---|
| システム PATH に同名のツールがあると、拡張機能はそちらを使う | Windows は、システム PATH をユーザー PATH より先に評価します。プロファイルを読まない場所では、anyver はこの順序を変えられません。 | 4.2 節の方法。 |
| 拡張機能は、ツール用の環境変数を持たない | `JAVA_HOME` や `DOTNET_ROOT` は、shim が起動するプロセスにだけ設定されます。VS Code 自身の環境にはありません。 | 拡張機能の設定（4.5 節）、または `anyver exec -- code .`。 |
| バージョンを変えても、拡張機能はすぐに追従しない | 拡張機能が、ツールの場所やバージョンを起動時に 1 回だけ調べるためです。 | ウィンドウの再読み込み。 |

### 7.2 Node.js と、npm・yarn・pnpm

| 制限 | 説明 | 対処 |
|---|---|---|
| npm 自体の更新は、よく使われる形のコマンドだけを見分ける | `npm install -g npm` の行き先を変える処理は、npm の起動時に読み込むスクリプトが、引数の形から判定しています。1 文字のオプションをまとめた書き方や、shim を通らない実行は、見分けられません（一覧は、[08-tools.md](08-tools.md) の `node`）。 | 見分けられなかった場合は、`doctor` の D-24 が知らせる。`npm uninstall -g npm` で取り除き、通常の形でやり直す。 |
| npm の更新は、Node.js のバージョンごとに必要 | npm は、Node.js のインストール先に同梱されています。 | 使っている Node.js のバージョンごとに、`npm install -g npm@latest` を実行する。 |
| `corepack enable` は使えない | corepack は、自分のコマンドが見つかったフォルダーに、`yarn` や `pnpm` の起動用のファイルを書きます。anyver では、それが shims フォルダーになる見込みです（V-44）。anyver は、shim の更新のときに、これらを取り除きます。 | `npm install -g corepack` を実行する。`yarn` と `pnpm` のコマンドは、それだけで使える。`doctor` の D-25。 |
| yarn 1.x のキャッシュは、ルートの外に残る | 場所を変える環境変数（`YARN_CACHE_FOLDER`）を、yarn 2 以降も読み、キャッシュをプロジェクトの中に置く設定のプロジェクトの動きが変わるためです（DEC-72）。 | yarn 1.x だけを使う場合は、`config.toml` で設定する（[13-tool-setup.md](13-tool-setup.md) の 6.7 節）。 |
| `npm install -g yarn` と `npm install -g corepack` は、両方は入れられない | どちらも、`yarn` という名前の起動用のファイルを作ります（推定）。 | 先に入れたほうを取り除いてから、入れる。迷う場合は、corepack を入れる。 |
| pnpm のストアは、ルートと別のドライブにあるプロジェクトでは、ルートの外に作られる | pnpm が、ハードリンクを作れる場所として、そのドライブの直下の `.pnpm-store` を選ぶためです。場所を固定すると、コピーになり、遅くなります（DEC-72）。 | ルートを、プロジェクトと同じドライブに置く。固定したい場合は、`config.toml` で設定する（[13-tool-setup.md](13-tool-setup.md) の 6.7 節）。 |
| ツール `pnpm` は、12 以降だけ | 11 は、配布物の形が違います。10 以前は、設定の読み方（環境変数の名前）も違います。 | 11 以前を指定しているプロジェクトでは、pnpm 12 が、指定された版を自分で取得して実行する。 |
| プロジェクトが 10 以前の pnpm を指定していると、pnpm のキャッシュと状態が、ルートの外に作られる | pnpm 12 が、指定された版に切り替わります。10 以前の pnpm は、anyver が設定する変数のうち、`PNPM_HOME` だけを読みます。ストアはルート内のままですが、キャッシュと状態は、pnpm の既定の場所に作られます。更新の通知も、止まりません。 | 残ったフォルダーは、削除してかまわない（[08-tools.md](08-tools.md) の 7 節）。 |
| yarn 2 以降の共有のキャッシュがなくなると、PnP を使うプロジェクトが、次の `yarn install` まで動かない | PnP は、キャッシュの中のファイルを、直接参照します。`anyver uninstall node --all` と、ルートの削除で、キャッシュが消えます（`anyver clean --tool-caches` では、消えません）。 | プロジェクトで、`yarn install` を実行する。 |
| `pnpm --version` が、`anyver current` と違う版を表示することがある | pnpm は、プロジェクトの `packageManager` に書かれた版へ、自分で切り替えます。anyver は、これを止めません（DEC-73）。 | 異常ではない。止める場合は、`config.toml` で設定する（[13-tool-setup.md](13-tool-setup.md) の 6.7 節）。 |
| pnpm が実行するスクリプトの中の `node` が、anyver の選んだものでないことがある | プロジェクトが `devEngines.runtime` で Node.js を指定していると、pnpm が、その Node.js を取得して使います。anyver は、これを止めません（DEC-73）。 | プロジェクトの指定に合わせて、`anyver use -l node <バージョン>` で、同じ版を設定しておく。止める場合は、`config.toml` で設定する（[13-tool-setup.md](13-tool-setup.md) の 6.7 節）。 |
| `pnpm add -g` は、shim 経由では使えない | pnpm が、コマンドの置き場が PATH にあることを確かめます。shim は、PATH を変えません。 | `anyver exec -- pnpm add -g <パッケージ>`。または `npm install -g <パッケージ>`。 |
| anyver 以外の方法で入れた pnpm や yarn と併用すると、置き場が分かれることがある | anyver は、置き場を向ける環境変数を、shim が起動したプロセスにだけ設定します。 | 入れ方を 1 つにそろえる（3.8 節）。 |

### 7.3 Python

| 制限 | 説明 | 対処 |
|---|---|---|
| pip で入れたコマンドと仮想環境は、ルートを移動すると動かない | Python の場所をフルパスで記録しているためです。 | 入れ直す、または作り直す。 |
| ブロックを加えてある PC で、shims がシステムフォルダーより後ろにあるシェルで仮想環境を有効にし、そこからブロックを読むシェルを起動すると、shims が仮想環境より前になる | ブロックは、shims がシステムフォルダーより後ろにあると、shims を PATH の先頭に加えるためです（[06-shell-integration.md](06-shell-integration.md) の 4 節）。当てはまる場合は、表の下に示します。 | 仮想環境は、ブロックを読み込んだシェルで有効にする。または、新しいシェルで有効にし直す。 |
| Windows の Python は、3.11.0 以降だけ | python.org が、展開するだけで使える形式を配布しているのが 3.11.0 以降だからです。3.11 と 3.12 の系列では、配布元が Windows 向けに公開した最後のバージョンまでしか選べません。 | 新しい系列を使う。 |

shims が仮想環境より前になるのは、次の場合です。

- cmd、またはプロファイルを読み込んでいない PowerShell で、仮想環境を有効にし、そこから `pwsh` や Git Bash を起動した場合。
- VS Code で、Python の拡張機能が、仮想環境を「環境変数の変更」として有効にする古い方式で、かつシェル統合が無効な場合。VS Code が、シェルの起動前に仮想環境を PATH に加え、その後でブロックが shims を先頭に置くためです（適用の順序は、要検証 V-23）。既定の方式（コマンドの入力）では起こりません。対処は、拡張機能の設定を既定に戻すか、シェル統合を有効にすることです。

ブロックを加えていない PC（`anyver setup` の既定）と、Linux では、起こりません。

### 7.4 anyver の操作と、ツール自身のコマンド

| 制限 | 説明 | 対処 |
|---|---|---|
| プロジェクトのフォルダーで、`-l` を付けずに `anyver use` を実行すると、PC 全体の設定が変わる | オプションなしの `use` は、グローバル設定に書き込みます。プロジェクトの `.anyver` は変わりません。 | `use` が、そのフォルダーでは別のバージョンが有効なままであることと、`-l` を付けた実行方法を表示します。PC 全体の設定を戻すには、`anyver use <ツール> <元のバージョン>` を実行します。 |
| ツール自身が持つ、更新や切り替えのコマンドの一部は、使えない | anyver の下では効かない、anyver の記録と食い違う状態になる、またはルートの外を変更するためです（`rustup default`、`flutter upgrade`、`pnpm setup` など）。 | 3.7 節の一覧にある、代わりの方法を使う。 |

### 7.5 ほかの資料に定義がある制限

shim の動きなどに由来する制限です。パッケージ管理コマンドと VS Code に限らず起こります。定義は、右の欄の資料にあります。食い違いを見つけた場合は、右の欄の資料を正とします。

| 制限 | 説明 | 対処 | 定義する資料 |
|---|---|---|---|
| グローバルに入れた Node.js のコマンドは、cmd を介して起動される | npm が作る `.cmd` を使うためです。Ctrl+C で止めたときに、確認の表示が出ることがあります。 | プロジェクトに入れて `npm run` から使う。 | [05](05-shim.md) の 12 節 |
| 拡張子まで指定したコマンド名（`npm.cmd` など）では、shim が使われない | shims フォルダーにあるのは `.exe` だけです。 | 拡張子のない名前で呼ぶ。 | [05](05-shim.md) の 12 節（V-35） |
| `anyver exec` の下で起動した PowerShell と、`anyver env` の出力を取り込んだ PowerShell では、npm が作った `.ps1` が使われ、実行ポリシーの影響を受ける | 共有フォルダーが PATH に入るためです。PowerShell は、同じフォルダーの中では `.ps1` を先に選びます。shim 経由では起こりません。 | `tsc.cmd` のように、拡張子を付けて呼ぶ。または、shim 経由で実行する。 | [13](13-tool-setup.md) の 3.4 節 |
| ビルドした .NET の実行ファイルを直接起動すると、実行環境が見つからないことがある | `DOTNET_ROOT` が設定されないためです。 | `dotnet run`、または `anyver exec -- <実行ファイル>`。 | [13](13-tool-setup.md) の 3.6 節 |
| MinGW でビルドした実行ファイルを直接起動すると、DLL が見つからないことがある | shims フォルダーには DLL がありません。 | `-static` でリンクする、または `anyver exec -- <実行ファイル>`。 | [13](13-tool-setup.md) の 3.6 節 |
| コンパイラーを含むツール（MinGW のツール）を入れると、設定していない場所でも、Rust や Go の動作が変わる | Rust と Go は、コマンドが PATH にあるかどうかで動作を決めます。shim は、設定していない場所でも PATH 上にあります。 | MinGW のツールを、PC 全体に設定しておく（オプションなしの `anyver use winlibs` で入れれば、そうなる）。`doctor` の D-22。 | [13](13-tool-setup.md) の 3.7 節 |
| 日本語の出力は、ツールによって文字コードが違う | UTF-8 で出力するツールと、システムの文字コード（932）で出力するツールがあります。anyver は、Windows で、マニフェストが `console_utf8` で指定したコマンドの実行中だけ、コンソールの出力コードページを切り替えます。同梱のマニフェストでは、`ninja`、`winlibs` と `winlibs-llvm` の GCC のコマンド、JDK 19 以降の `java` のコマンドです。`python` と `java`（JDK 19 以降）は、パイプへの出力を UTF-8 にします。出力を、コードページ 932 として読む相手では、文字化けします。 | PowerShell で出力を取り込む場合は、プロファイルで、出力の文字コードを UTF-8 にします。 | [13](13-tool-setup.md) の 3.5 節 |
