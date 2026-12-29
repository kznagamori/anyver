# 13. ツールごとの前提と個別設定

開発ツールの中には、配布物を展開しただけでは足りず、別のソフトウェアや設定を必要とするものがあります。必要な設定が、エラーメッセージからは分からない場合もあります。たとえば、gnu の Rust を WinLibs と組み合わせる場合のリンカーの設定がそうです。

この資料は、そのような前提と設定をツールごとに挙げ、anyver がどこまで行うかを定めます。

動きの定義は、[03-architecture.md](03-architecture.md)、[04-cli.md](04-cli.md)、[05-shim.md](05-shim.md)、[06-shell-integration.md](06-shell-integration.md)、[07-manifest.md](07-manifest.md)、[08-tools.md](08-tools.md) にあります。この資料は、それらをツールごとの場面に当てはめたものです。食い違いを見つけた場合は、それらを正とし、この資料を直してください。

ただし、次の節は、ほかの資料から参照される定義元です。次の内容は、この資料を正とします。

| 節 | この資料が定める内容 | 参照する資料 |
|---|---|---|
| 3 節 | PC 全体に関わる注意。パスの制限の根拠（3.1 節）、文字コードの調査結果と、`console_utf8` を指定するツールと理由（3.5 節）、成果物を直接実行する場合の注意（3.6 節）、shim が常に PATH にあることの影響（3.7 節）。 | [03](03-architecture.md)、[05](05-shim.md)、[06](06-shell-integration.md)、[07](07-manifest.md)、[08](08-tools.md)、[12](12-ecosystem.md) |
| 6 節 | `config.toml` の設定例。 | [04](04-cli.md)、[06](06-shell-integration.md)、[07](07-manifest.md)、[08](08-tools.md) |
| 7.1 節 | 同梱のマニフェストの `[notes]` を書くツールと、案内する内容の一覧。文面は、[08-tools.md](08-tools.md) の各ツールの節が正です。 | [07](07-manifest.md)、[08](08-tools.md) |
| 9 節 | 症状から原因と対処を探す表（[01-requirements.md](01-requirements.md) の FR-26）。 | [01](01-requirements.md)、[08](08-tools.md)、[10](10-roadmap.md) |

「MinGW のツール」は、`winlibs` または `winlibs-llvm` を指します（どちらか一方を設定します。定義は [README.md](README.md) の用語の表と、[08-tools.md](08-tools.md) の `winlibs-llvm`）。両方に当てはまる条件は、この語で書きます。コマンドの例は、`winlibs` で書きます。

## 1. 確認の状況

この資料の内容は、2026-12-22 の調査に基づきます（`winlibs-llvm` の内容は、2026-12-23 の調査。yarn、corepack、pnpm の内容は、2026-12-24 の調査）。

各項目には、確認の区分（確認済み、実機で確認、推定、要検証、仕様）を付けます。区分の定義は、[12-ecosystem.md](12-ecosystem.md) の 1 節にあります。出典の番号 `[n]` は [02-research.md](02-research.md) の 9 節の一覧、検証項目の番号（V-xx）は [11-decisions.md](11-decisions.md) の 4 節のものです。

**anyver を使った実機での確認は、行っていません。** 「実機で確認」は、開発用の PC で、anyver を使わずに確かめたものです。ツールを実装するフェーズで、該当する節の内容を実機で確かめます（8 節）。結果は [11-decisions.md](11-decisions.md) の 4.1 節の表の「結果」の欄に書き、この資料の該当する節を、結果に合わせて直してください。

## 2. 扱いの方針

前提と設定を、次の 4 つに分けて扱います。この資料の表の「扱い」の列は、この A〜D です。

| 扱い | 内容 | 例 | anyver が行うこと |
|---|---|---|---|
| A | 起動するプロセスへの環境変数で済むもの | `GOPATH`、`JAVA_HOME`、`npm_config_prefix` | マニフェストの `[env]` で自動的に設定します。 |
| B | ルート内のファイル、または anyver の設定で済むもの | cargo の設定ファイル、npm の起動時に読み込むスクリプト、sccache、文字コードの指定 | cargo の設定ファイルは Rust のインストール時に、npm のスクリプトは Node.js のインストール時に書きます（4.1 節、4.4 節）。それ以外は、利用者が `config.toml` に書きます（6 節）。 |
| C | PC 側の準備が必要なもの | Visual Studio Build Tools、Git、長いパスの有効化、開発者モード、Ubuntu のパッケージ | anyver は変更しません。インストール後の案内（マニフェストの `[notes]`。7.1 節）と説明書で知らせます。`anyver doctor` は、このうち、長いパスの設定の状態だけを表示します（D-23。7.2 節）。 |
| D | 別のツールの環境変数や、本物のフォルダーが必要なもの | `ANDROID_HOME`、`LIBCLANG_PATH`、MinGW の DLL、`DOTNET_ROOT` | `anyver exec` または `anyver env` を使います（5 節）。 |

次の規則を守ります。

- **anyver は、OS の設定と、ルートの外にある他ツールの設定ファイルを変更しません**（[01-requirements.md](01-requirements.md) の「守る原則」の 1 と 7）。
- **同梱のマニフェストが既定で設定する環境変数は、次の 3 種類です。** 分類の定義は、[07-manifest.md](07-manifest.md) の 4.7 節にあります。
  1. ツールが動くために必要な変数（`JAVA_HOME`、`DOTNET_ROOT`、`ANDROID_HOME`、`LIBCLANG_PATH`）。
  2. データとキャッシュの置き場を、ルート内に向ける変数（`GOPATH`、`npm_config_prefix`、`CARGO_HOME`、`PIP_CACHE_DIR`）。
  3. anyver の管理と食い違う動作を止める変数（`GOTOOLCHAIN=local`、`RUSTUP_TOOLCHAIN`、`DOTNET_MULTILEVEL_LOOKUP=0`、`DOTNET_ADD_GLOBAL_TOOLS_TO_PATH=0`、`PNPM_CONFIG_UPDATE_NOTIFIER=false`）。「anyver の管理」とは、anyver が選んだバージョンが動くことと、ルートの外を変更しないことです。ツールの更新の通知は、案内されるコマンドが anyver の下で使えず、変数で止められる場合に限って、止めます（`pnpm`）。pnpm が、プロジェクトの指定の版へ自分で切り替える動作は、例外として、止めません（DEC-73）。

  このほか、別のインストール先を指してしまう変数（`GOROOT`、`PYTHONHOME` など）を、空の値で取り除きます。
- **これ以外の、ツールの既定の動作を変える変数は、既定では設定しません。** 出力の文字コード、メッセージの言語、利用状況の送信、コンパイル結果の再利用など、利用者の好みで決まるものです。利用者が `config.toml` で指定します（6 節）。例外は 1 つで、Windows でパイプへの出力を UTF-8 にそろえる `PYTHONIOENCODING` です（3.5 節。DEC-61）。
- **ツール固有の判断を shim に入れません。** shim は、インストール記録に書かれた内容（環境変数、`launch`、`console_utf8`）を適用するだけで、ツールごとの条件分岐を持ちません。

## 3. PC 全体に関わる注意

### 3.1 パスの空白と非 ASCII 文字

| ツール | 対象のパス | 影響 | 確認 |
|---|---|---|---|
| `winlibs`、`winlibs-llvm` | インストール先 | 配布元が、空白を含まない場所に置くよう指定しています。 | 確認済み [142] |
| `flutter` | インストール先 | 配布元が、空白と特殊文字を含まない場所に置くよう指定しています。 | 確認済み [177] |
| `android-sdk` | SDK の場所 | Flutter は、空白を含む場所を「未対応」と表示します。NDK は、空白を含む場所でエラーになります。 | 確認済み [179]（NDK は推定） |
| `rust`（`x86_64-pc-windows-gnu`、1.94 と 1.95） | プロジェクトのパス（ビルドの出力先） | 空白があると、リンクに使うツールが失敗します。1.96.0 で修正されています。ルートと、ツールチェーンの置き場のパスは、関係しません。 | 確認済み [144][294] |
| `node`（ネイティブ拡張のビルド） | ユーザー名、プロジェクトのパス | 非 ASCII 文字や空白で失敗した報告があります（古い報告で、現在の版での状況は確かめていません）。 | 推定 |
| Android のビルド（Gradle のプラグイン） | プロジェクトのパス | 非 ASCII 文字があると、Windows でエラーになります。設定で無効にできます。 | 推定 |
| `go`、`python`、`java`、`dotnet`、`cmake`、`ninja`、`dart` | — | 制限についての公式の記載は見つかりませんでした。 | — |
| `pnpm` | — | 調べていません。 | — |

anyver の扱いは次のとおりです。

- **ルートのパスは、エラーにせず、注意を表示します。** インストール用スクリプトと `setup` が、空白または非 ASCII 文字を含むルートに対して、影響するツールを示して注意を表示します。`doctor` は、D-01（重要度は警告）として表示します（[03-architecture.md](03-architecture.md) の 2 節の「ルートの場所」）。
- **マニフェストで `plain_path = true` と指定したツール**（`winlibs`、`winlibs-llvm`、`flutter`、`android-sdk`）は、そのようなルートへ `install` するときにも、注意を表示します（[07-manifest.md](07-manifest.md) の 4.1 節）。`plain_path` を指定するのは、配布元が、インストール先の制限を明記しているツールだけです。`rust` の不具合は、プロジェクトのパスの問題なので、`rust` には指定しません。
- プロジェクトのパスは、anyver の管理の外です。説明書に注意を書きます。

### 3.2 長いパス

Windows では、既定でパスの長さが 260 文字に制限されます。制限を外すには、レジストリの `LongPathsEnabled` を 1 にすること（管理者権限が必要）と、アプリケーション側が対応していることの両方が必要です（確認済み [163]）。

| 項目 | 内容 |
|---|---|
| 影響を受けやすいもの | 深い階層を作るツール。`node_modules`、pip のパッケージ、cargo の依存クレートの置き場、Flutter。 |
| 対応しているツール | Python は、`LongPathsEnabled` を有効にすれば追加の設定は不要です（確認済み [150]）。Node.js、Go、Flutter の対応状況は、調査では確認できませんでした。 |
| Git | Git for Windows は、別に `core.longpaths` の設定が必要です（推定）。 |
| anyver の扱い | 設定を変更しません。`doctor` が、`LongPathsEnabled` の状態を情報として表示します（D-23）。ルートを短いパスに置くことが、最も簡単な対策です。 |

### 3.3 開発者モード（シンボリックリンク）

anyver 自体は、開発者モードを必要としません（Windows ではシンボリックリンクを作りません）。次のツールは、ツール自身が必要とします。

| ツール | 場面 | 起こること | 確認 |
|---|---|---|---|
| `flutter` | プラグインを含むプロジェクトのビルド（Windows） | シンボリックリンクを作れないと、エラーで終了します。 | 確認済み [178] |

### 3.4 PowerShell の実行ポリシー

実行ポリシーの既定値は、Windows に最初から入っている Windows PowerShell 5.1 が `Restricted`、PowerShell 7 が `RemoteSigned` で、別々に設定されます（確認済み [188][189][190]）。

- `Restricted` では、`.ps1` のスクリプトを実行できません（確認済み [162]）。
- `RemoteSigned` では、PC の中で作ったスクリプトは実行できます。

| 対象 | 影響 |
|---|---|
| anyver の shim | 影響を受けません。shim は `.exe` です。shims フォルダーには、npm が作る `.ps1` がありません。 |
| `anyver exec` の下で起動した PowerShell と、`anyver env` の出力を取り込んだ PowerShell | 影響を受けます。共有フォルダー（`<ルート>\data\node\npm` など）が PATH に入ります。PowerShell は、同じフォルダーの中では `.ps1` を先に選ぶので（確認済み [100]）、npm が作った `tsc.ps1` などが使われます。`.ps1` を実行できない実行ポリシーでは、エラーになります。 |
| インストール用スクリプト | 影響を受けません。`irm` で取得した内容を `iex` で実行する形は、スクリプトファイルの実行ではないためです（確認済み [188]）。 |
| プロファイルのブロック | Windows では、既定では加えません。`anyver setup --profile` も、プロファイルを実行できない実行ポリシーの PowerShell には、ブロックを加えません。 |
| Python の仮想環境の `Activate.ps1` | Windows PowerShell 5.1 の既定（`Restricted`）では、実行できません。実行ポリシーを変えるか、cmd 用の `activate.bat` を使います（確認済み [156]）。 |

- **プロファイルのブロックを加えない理由**: プロファイルを実行できない実行ポリシーで、プロファイルのファイルがあると、PowerShell を起動するたびにエラーが表示されます（確認済み [191]）。ブロックがなくても、ユーザー PATH の shims によって、コマンドは使えます（[06-shell-integration.md](06-shell-integration.md) の 4 節）。
- **`exec` と `env` の下の PowerShell で `.ps1` がエラーになる場合**: `tsc.cmd` のように、拡張子を付けて呼びます。または、`exec` と `env` を使わずに、shim 経由で実行します。npm 自体を更新した後にできる `npm.ps1` も、同じです（[08-tools.md](08-tools.md) の `node`）。`anyver exec -- tsc` のように、`exec` が直接起動するコマンドは、`.ps1` を探さないので、影響を受けません（[04-cli.md](04-cli.md) の `exec`）。

anyver は、実行ポリシーを変更しません。

### 3.5 文字コード（日本語の Windows での文字化け）

日本語の Windows では、システムの文字コード（ANSI コードページ）と、コンソールのコードページの既定が、どちらも 932 です。UTF-8 で出力するツールと、932 で出力するツールが混ざっているので、表示する側や読み取る側と食い違うと、文字化けします。原因は 2 種類あり、対処が違います。

**(1) コンソールへの表示**

| ツール | コードページ 932 のコンソールでの表示 | 理由 | 確認 |
|---|---|---|---|
| `ninja`（1.11 以降） | 文字化けします（ビルドの説明、パス）。 | UTF-8 のバイト列を、そのまま書きます。 | 確認済み [258][260]。実機で確認（1.11.1） |
| `winlibs`、`winlibs-llvm` の GCC（13〜15） | 文字化けします（日本語のファイル名など）。 | 同上。GCC 16 は、コンソールへは Unicode の API で書きます。 | 確認済み [262][263]。実機で確認（WinLibs の GCC 15.1.0） |
| `cmake`、`python`、`node`、`java`、`dotnet`、cmd | 正しく表示されます。 | Unicode の API で書くか、コンソールのコードページに合わせて書きます。 | 実機で確認（CMake 3.28.1、Python 3.12.2、Node.js 22.23.1、JDK 17、.NET SDK 10） |
| `go`、`rust`、`winlibs-llvm` の Clang | 正しく表示される見込みです。 | コンソールへは、Unicode の API で書きます。 | 確認済み（ソース）[279][280][281]。表示の結果は推定 |
| `dart`、`flutter` | 正しく表示される見込みです。 | Dart の実行環境が、自分でコードページを 65001 にして、終了時に戻します。 | 確認済み（ソース）[273]。表示の結果は推定 |

**anyver の扱い**: shim は、マニフェストが `console_utf8` で指定したコマンドに限り、実行中だけコンソールの出力コードページを 65001 にし、終了時に戻します（[05-shim.md](05-shim.md) の 6.4 節。DEC-60）。同梱のマニフェストで `console_utf8` を指定するツールと理由は、次のとおりです。ほかのツールには、指定しません。

| ツール | 指定するコマンド | 理由 |
|---|---|---|
| `ninja`（1.11 以降） | `ninja` | UTF-8 のバイト列を、そのままコンソールへ書くためです。 |
| `winlibs`、`winlibs-llvm`（GCC 13 以降） | GCC のコマンド（`gcc`、`g++` など。一覧は [08-tools.md](08-tools.md) の `winlibs`） | 同上。`mingw32-make`、`ld`、`gdb` は、システムの文字コードで出力するので、指定しません。Clang などの LLVM のコマンドは、コンソールへ Unicode の API で書くので、指定しません。 |
| `java`（JDK 19 以降） | すべてのコマンド | パイプへの出力を UTF-8 にする指定（次の (2)）が、コンソールへの出力にも効くためです。指定だけを行うと、コードページ 932 のコンソールで文字化けします（[08-tools.md](08-tools.md) の `java`。DEC-61）。 |

- コンソールの出力コードページを 65001 にしてから、`ninja`（1.11.1）と GCC（15.1.0）を起動した場合に、どちらも正しく表示されることは、実機で確認済みです。anyver の shim で切り替えた場合の動きは、要検証です（V-47）。
- `anyver exec` は、起動するコマンドが `console_utf8` に一致するかどうかを調べません。対象のツールのうち、`console_utf8` の指定があるものが 1 つでもあれば、実行中だけ、同じ方法で出力コードページを切り替えます（[04-cli.md](04-cli.md) の `exec`）。`exec` の下では、ツールが shim を通らずに起動されるためです。
- `anyver env` は、コードページを変えません。出力を取り込んだシェルから直接起動したツールには、切り替えが働きません。
- `anyver exec` で起動したプログラムが、別のコンソールを開く場合（`anyver exec -- code .` で起動した VS Code の統合ターミナルなど）は、そのコンソールには、切り替えが及びません（推定）。

**(2) パイプやファイルへの出力**

出力を、AI エージェント、VS Code のタスク、PowerShell のパイプ、ファイルが受け取る場合です。

| ツール | パイプへの出力の文字コード | 確認 |
|---|---|---|
| `ninja`、GCC、`cmake`、`node`、`dotnet` | UTF-8 | 実機で確認 |
| `go`、`rust`、Clang | UTF-8 | 確認済み（ソース）[279][280][281] |
| `python`（3.14 以前） | システムの文字コード（932）。3.15 からは UTF-8。 | 確認済み [269][270]。実機で確認（3.12.2） |
| `java` | システムの文字コード（MS932）。コンソールのコードページを変えても、変わりません。 | 確認済み [271][284]。実機で確認（JDK 17） |
| cmd の内部コマンド、Visual C++ のコンパイラー | コンソールの出力コードページ | cmd は実機で確認。コンパイラーは確認済み [264] |

受け取る側の読み方は、次のとおりです。

| 受け取る側 | 読み方 | 確認 |
|---|---|---|
| Codex | UTF-8 として読みます。PowerShell を呼ぶたびに、出力の文字コードを UTF-8 にします。 | 確認済み（ソース）[274] |
| Claude Code | UTF-8 の出力は、読めました。932 の出力は、そのまま届いた場合は読めましたが、PowerShell のパイプや `2>&1` を通した場合は、文字化けしました。 | 実機で確認（PowerShell 7.6.9 と Git Bash から使った Claude Code）。仕様としての記載は、見つかっていません [275] |
| PowerShell（対話での利用） | 取り込んだ出力（変数への代入、コマンドレットへのパイプ）を、最初に調べたコンソールのコードページ（932）で読みます。UTF-8 の出力は、文字化けします。 | 確認済み [267]。実機で確認（PowerShell 7.6.9） |

**anyver の扱い**: Windows では、`python` の標準入出力と、`java`（JDK 19 以降の `java`、`javac`、`jar`）の標準出力・標準エラー出力を、既定で UTF-8 にします（DEC-61）。anyver が起動する主なツールの、パイプへの出力が、UTF-8 でそろいます。

| ツール | 方法 | 変えないもの |
|---|---|---|
| `python` | 環境変数 `PYTHONIOENCODING=utf-8` | ファイルの読み書きの既定の文字コード。コンソールへの表示。 |
| `java`（JDK 19 以降） | `-Dstdout.encoding=UTF-8` と `-Dstderr.encoding=UTF-8` を、前に付けて起動する（`launch`）。コンソールの出力コードページも、実行中だけ 65001 にする。 | 既定の文字コード（`file.encoding`）。JDK 18 以前の動き。 |

- マニフェストに書く値は、[08-tools.md](08-tools.md) の `python` と `java` にあります。
- anyver の shim を通した場合の動き（JDK 21 と 25、Python 3.11、3.13、3.14、AI エージェントでの読み取り）は、要検証です（V-49）。

**残る注意**

- **PowerShell で、出力を変数やパイプに取り込む場合**: UTF-8 で出力するツールの日本語は、文字化けします。anyver を使わない場合も、Node.js や Go で同じことが起こります。PowerShell のプロファイルに次の 1 行を書くと、直ります。この 1 行は、その PowerShell のコンソールの出力コードページを 65001 にします。anyver は、プロファイルにこの行を書きません。

  ```powershell
  [Console]::OutputEncoding = [System.Text.Encoding]::UTF8
  ```

- **cmd のパイプ**（`python x.py | findstr ...` など）: 受け取る側のコマンドが、UTF-8 のバイト列を、コードページ 932 のコンソールへそのまま書くので、文字化けします。`chcp 65001` を実行してから使います。
- **shim を通らない実行**: 有効にした仮想環境の Python と、`JAVA_HOME` の下の `java.exe` を直接起動するプログラムには、anyver の指定が付きません。
- **`anyver exec` と `anyver env` の下**: Java の指定（`launch`）は、付きません。本物のフォルダーが PATH に入り、本物の `java.exe` が直接動くためです（[04-cli.md](04-cli.md) の `exec`。DEC-69）。パイプへの出力は、システムの文字コード（MS932）になります。Python の指定は、環境変数なので、`exec` と `env` の下でも付きます。
- **shim が強制終了された場合**: コンソールが 65001 のまま残ります。`chcp 932` を実行するか、ターミナルを開き直します（[05-shim.md](05-shim.md) の 12 節）。
- **既定の指定を元に戻す方法**: Python は、`config.toml` で戻します。Java は、`config.toml` では戻せないので、マニフェストを手元で上書きします。方法は、6.2 節（Python）と 6.3 節（Java）にあります。
- **anyver が設定しないもの**: 次の表の設定は、動作の変わる範囲が広いので、anyver は設定しません。必要な利用者が設定します。Gradle を除き、`config.toml` に書きます（6 節に例があります）。Gradle は、プロジェクトの `gradle.properties` に書きます。

| ツール | 内容 | 設定 | 確認 |
|---|---|---|---|
| `python`（3.14 以前） | ファイルの読み書きの既定も、UTF-8 にします（3.15 からは、これが既定です）。 | `PYTHONUTF8=1` | 確認済み [150][270] |
| `java`（18 以前） | 既定の文字コードを、UTF-8 にします。ソースファイルの読み方も変わります。 | `JAVA_TOOL_OPTIONS=-Dfile.encoding=UTF-8` | 実機で確認（JDK 17。`javac` の出力が UTF-8 になる） |
| Gradle（Android や Java のプロジェクトのビルド） | ビルド用のプロセスの文字コードは、プロジェクトの `gradle.properties` で指定します。 | `org.gradle.jvmargs=-Dfile.encoding=UTF-8` | 確認済み [175] |
| `dotnet` | メッセージの言語を固定できます。 | `DOTNET_CLI_UI_LANGUAGE=en` | 確認済み [167] |

### 3.6 shim を通さずに実行する成果物

shim が設定する環境変数は、shim が起動したプロセスにだけ渡ります。また、shims フォルダーには実行ファイルの shim しかなく、DLL はありません。そのため、ビルドした成果物を直接実行すると、次のことが起こります。

| 成果物 | 必要なもの | 起こること | 対処 | 確認 |
|---|---|---|---|---|
| MinGW でビルドし、ランタイムを動的にリンクした実行ファイル（C++ のプログラムなど） | `libstdc++-6.dll`、`libgcc_s_seh-1.dll`、`libwinpthread-1.dll` があるフォルダー（WinLibs の `bin`）が PATH にあること | DLL が見つからず、起動しません。 | `-static` を付けてリンクします。または `anyver exec -- .\app.exe` で実行します（`exec` は本物のフォルダーを PATH に加えます）。 | 推定 |
| .NET でビルドした実行ファイル | `DOTNET_ROOT` | .NET の実行環境が見つからないことがあります。 | `dotnet run`、または `anyver exec -- .\app.exe`。 | 推定（PK-27） |
| `JAVA_HOME` を参照するスクリプトやツール | `JAVA_HOME` | JDK が見つかりません。 | `anyver exec`、または `anyver env` の出力をシェルに取り込みます。 | 仕様 |

- Rust だけで書いた gnu 向けの実行ファイルは、通常これらの DLL を必要としません（推定）。
- `exec` は、`.\app.exe` のように区切り文字を含む名前を、PATH から探さず、そのパスのファイルとして探します（[04-cli.md](04-cli.md) の `exec`。DEC-69）。
- `java` と `android-sdk` の両方が有効な場所でも、`exec` と `env` は `JAVA_HOME` を設定します。`android-sdk` は `JAVA_HOME` を取り除く指定を持ちますが、値を設定する指定が、取り除く指定に優先するためです（DEC-68）。

### 3.7 shim が常に PATH にあることの影響

shim は、ツールをインストールした時点で shims フォルダーに作られます。そのフォルダーでバージョンを設定していなくても、PATH 上にはファイルが存在します。一部のツールは、「コマンドが PATH にあるか」だけで動作を決めるので、次の影響があります。

| ツール | 判定のしかた | 影響 | 対処 | 確認 |
|---|---|---|---|---|
| `rust`（gnu） | PATH に `x86_64-w64-mingw32-gcc.exe` があれば、同梱のリンカーを使わず、それでリンクします。実行はせず、ファイルの有無だけで決めます。 | MinGW のツールを入れると、**そのバージョンを設定していない場所で、Rust のリンクが失敗します**（shim がバージョンを決められないため）。 | MinGW のツールを、PC 全体に設定します。`doctor` が検出します（D-22）。詳細は 4.1 節。 | 確認済み（rustc の動き）[129][131]。anyver での結果は要検証（V-32） |
| `go` | `CGO_ENABLED` と `CC` が未設定のとき、PATH に `gcc` があれば cgo を有効にします。 | MinGW のツールを入れると、cgo の既定が有効に変わります。cgo を使うパッケージは、`gcc` のバージョンを設定していない場所でビルドに失敗します。 | MinGW のツールを、PC 全体に設定します。または、cgo が不要なら `CGO_ENABLED=0` を指定します。 | 確認済み（Go の動き）[147]。anyver での結果は要検証（V-32） |
| `cmake` | PATH からコンパイラーを探し、見つけたものを実行して調べます。 | `gcc` の shim が見つかり、バージョンが未設定の場所では、構成に失敗します。他のコンパイラーの検査には進みません。 | MinGW のツールを、PC 全体に設定します。または、`CC` と `CXX`、もしくは CMake の変数でコンパイラーを指定します。 | 推定。anyver での結果は要検証（V-32） |

これは、shim 方式に共通の性質です。**コンパイラーを含むツール（MinGW のツール）は、PC 全体に設定しておくことを勧めます。**

- オプションなしの `anyver use winlibs` で入れれば、PC 全体に設定されます。インストール後の案内にも表示します（7.1 節）。
- 上の表の問題が起こるのは、`anyver install` で入れただけの場合と、`-l` でプロジェクトにだけ設定した場合です。
- **入れてあるのに、PC 全体に設定していない場合**は、`anyver use winlibs <入れてあるバージョン>` を実行します。入れてあるバージョンは、`anyver list winlibs` で確かめます。バージョンを省略すると、最新版が選ばれ、入っていなければ、もう一度ダウンロードされます（約 280 MB）。最新版でよければ、省略してかまいません。入れてあるのが `winlibs-llvm` の場合は、`anyver use winlibs-llvm <入れてあるバージョン>` を実行します。

### 3.8 ウイルス対策ソフト

- Go の公式の FAQ は、Go で作った実行ファイルや Go 本体が誤って検出されることがある、としています（確認済み [187]）。
- Flutter の配布元は、ウイルス対策ソフトが Flutter のファイルを隔離することがある、としています（確認済み [177]）。
- anyver は、除外の設定を変更しません。ルートを除外に登録する方法を、説明書で案内します（[06-shell-integration.md](06-shell-integration.md) の 1 節）。
- ウイルス対策ソフトが、展開した直後のファイルを検査のために開いていると、名前の変更や削除が「アクセスが拒否されました」で失敗することがあります。rustup と Go は、このような失敗をやり直す処理を持っています（確認済み [212][213]）。anyver も、短い間隔でやり直します（[03-architecture.md](03-architecture.md) の 8 節）。

## 4. ツール別

各表の「扱い」の列は、2 節の A〜D です。「—」は、4 つのどれにも当たらない項目です（事実の説明、anyver の仕様そのもの、利用者がプロジェクトの側で行う設定）。確認の区分（1 節）は、内容の欄に括弧で書くか、「確認」の列に書きます。

環境変数の名前と値は、[08-tools.md](08-tools.md) の各ツールの表に定義します。この節には、利用者に見える影響があるものだけを書きます。

### 4.1 Rust（Windows、`x86_64-pc-windows-gnu`）

**同梱されているもの**（確認済み [127][128]。実機で確認）

- gnu の Rust には、`rust-mingw` という部品が既定で入ります。中身は、リンク専用の `x86_64-w64-mingw32-gcc.exe`、`ld.exe`、`dlltool.exe` と、MinGW-w64（MSVCRT 版）のライブラリです。
- そのため、**Rust だけで書かれたプロジェクトは、MinGW のツールがなくてもビルドできます。**
- 同梱の gcc は、C のソースをコンパイルできません。

**MinGW のツールが必要になる場面**（確認済み [139][140]）

| 場面 | 必要なコマンド |
|---|---|
| C や C++ のソースを含むクレート（`cc` クレートを使うもの） | `gcc`、`g++`、`ar` |
| CMake を使うクレート | `cmake`、`mingw32-make`（WinLibs に同梱） |
| リソースを埋め込むクレート | `windres` |
| C のヘッダーから Rust のコードを生成するクレート（bindgen） | libclang（`winlibs-llvm` に含まれます。`winlibs` には含まれません。5 節） |

**MinGW のツールとの関係**

MinGW のツールは、Rust に必須ではなく、必要な場合に追加するものとして扱います（DEC-44）。Rust のインストール時に、自動では入りません。

| 状態 | Rust のリンクに使われるもの |
|---|---|
| MinGW のツールを入れていない | 同梱のリンカー。PATH 上の別の場所に `x86_64-w64-mingw32-gcc.exe` がある場合は、そちらが使われます（Rust の仕様）。 |
| MinGW のツールを入れてあり、その場所でバージョンが設定されている（グローバル設定を含む） | WinLibs の gcc（shim 経由）。C ランタイムも WinLibs のものになります。 |
| MinGW のツールを入れてあるが、その場所でバージョンが設定されていない | **リンクに失敗します**（3.7 節）。 |

- 3 行目の状態を避けるため、**MinGW のツールは、PC 全体に設定しておくことを勧めます**（オプションなしの `anyver use winlibs` で入れれば、そうなります）。`rust` と MinGW のツールのインストール後の案内に表示し、`doctor` の D-22 が検出します。入れてあるのに設定していない場合の対処は、3.7 節にあります。
- rustc と、C をコンパイルするクレートは、どちらも shim を通って同じ WinLibs を使います。同梱のリンカーと WinLibs のコンパイラーが混ざることはありません。
- Rust 1.101 以降は、リンクに使う MinGW に Binutils 2.44 以上を求めます（確認済み [130]）。古いバージョンの MinGW のツールを使い続けている場合は、新しいものに替えます。
- `winlibs` と `winlibs-llvm` は、どちらか一方だけを設定します（4.10 節）。

**cargo の設定ファイル**（DEC-45）

内蔵処理 `rustup` は、ホストが `x86_64-pc-windows-gnu` の Rust をインストールするとき、`<ルート>\data\rust\cargo\config.toml` がなければ、リンカーのオプションを 3 つ書いたファイルを作ります。ファイルの内容と、作る条件は、[08-tools.md](08-tools.md) の `rust` の「cargo の設定ファイル」に定義します。この節には、位置づけ、調査結果、副作用を書きます。

- このファイルは、cargo が最も低い優先度で読む利用者単位の設定です（anyver は `CARGO_HOME` をルート内に向けています）。ルートの外には何も書きません。
- **ファイルが既にある場合は、変更しません。** 利用者が編集した内容を保ちます。設定を外したい場合は、ファイルを削除せず、該当する表を消して残します（ファイルがなければ、次のインストールでもう一度作られるためです）。
- ホストが msvc の場合と、Linux では作りません。

この設定についての調査結果は次のとおりです。

| 項目 | 内容 | 確認 |
|---|---|---|
| 位置づけ | Rust の公式の文書が求める設定ではありません。特定のエラーを避けるための回避策です。 | 確認済み（公式の文書に、この設定を求める記載がない） |
| 各オプションの意味 | `--exclude-libs=ALL` と `--exclude-all-symbols` は、DLL を作るときにシンボルを自動でエクスポートしないようにします。`--allow-multiple-definition` は、同じシンボルが複数定義されていてもエラーにせず、最初の定義を使います。 | 確認済み [137] |
| 関係する既知のエラー | エクスポートするシンボルの数が上限（65,535）を超える `export ordinal too large`。Rust とライブラリの版の組み合わせで起こる `multiple definition of ...`。 | 確認済み [133][134][135][136] |
| 既定で書く理由 | 依頼者の経験では、実際のプロジェクトはこの設定がないとビルドに失敗することが多く、エラーメッセージからはこの設定が必要だと分かりません。前身ツールも、インストール時に同じ設定を書いていました。 | 仕様（DEC-45。理由は、依頼者の回答） |
| どの場面で必要になるか | 調査で確かめたのは、「Rust だけの小さなプロジェクトは設定なしでビルドできる」ことと、「上記のエラーが特定の条件で起こる」ことまでです。どの種類のプロジェクトで必要になるかは、フェーズ 3 で、実機で記録します。 | 要検証（V-31） |

副作用があります。説明書に載せます。

| 副作用 | 内容 | 確認 |
|---|---|---|
| 本当の重複定義も通る | `--allow-multiple-definition` は、意図しない名前の衝突もエラーにしません。 | 確認済み [137] |
| プロジェクトの `[build] rustflags` が効かなくなる | cargo は、`target.<種類>.rustflags` が 1 つでもあると、`build.rustflags` を読みません。プロジェクトでオプションを足す場合は、`[target.x86_64-pc-windows-gnu]` の `rustflags` に書きます（配列は、利用者単位の設定の後ろに結合されます）。 | 確認済み [138] |
| 環境変数 `RUSTFLAGS` を設定すると、この設定が効かなくなる | `RUSTFLAGS` があると、設定ファイルの `rustflags` はすべて無視されます。anyver は `RUSTFLAGS` を取り除かないので、シェルにあれば、そのまま cargo に渡ります。`doctor` の D-20 が知らせます。 | 確認済み [138] |
| 書式が違う設定とは合成できない | プロジェクトが同じキーを文字列の形（`rustflags = "..."`）で書いていると、cargo がエラーにします。 | 確認済み（cargo のソース） |
| GNU のリンカー向けである | リンカーを別のもの（lld など）に替えた場合は、通らない可能性があります。 | 推定 |

**msvc 版を使う場合**

方法は 2 つあります。ホストを msvc にする方法（PC 全体で msvc を使う場合）と、gnu のまま、ビルドの対象として msvc を追加する方法（プロジェクトごとに使い分ける場合）です。手順は、[08-tools.md](08-tools.md) の `rust` の「msvc 版を使う場合」に定義します。ホストを msvc にする設定の例は、6.1 節にあります。

- どちらも、Visual Studio Build Tools（C++ のビルドツールと Windows SDK）を利用者が別途入れる必要があります（扱いは C）。ない場合は、`link.exe` が見つからないというエラーになります（9.2 節）。
- ホストが msvc の場合、MinGW のツールは不要で、cargo の設定ファイルも作りません。
- 1 つのバージョンに入れられるホストは 1 種類です。同じバージョンの gnu と msvc を同時には持てません。ホストを変える場合は、アンインストールして入れ直します（[08-tools.md](08-tools.md) の `rust`）。

**そのほか**

| 項目 | 内容 | 扱い |
|---|---|---|
| sccache | `cargo install sccache` で入れ、`config.toml` の `[tools.rust.env]` に `RUSTC_WRAPPER` を書きます（6.1 節）。入れた `sccache` は共有フォルダーにあるので、shim から起動されます。 | B |
| VS Code でのデバッグ | gnu の成果物のデバッグ情報は DWARF 形式なので、CodeLLDB の拡張機能、または gdb（WinLibs に同梱）を使います（確認済み [145][146]）。設定は、[12-ecosystem.md](12-ecosystem.md) の 4.4 節にあります。 | — |
| プロジェクトのパスの空白 | Rust 1.94 と 1.95 に、不具合があります（3.1 節。確認済み [144][294]）。 | — |

### 4.2 Rust（Linux）

| 項目 | 内容 | 扱い |
|---|---|---|
| リンクに使う C コンパイラー | Rust は、リンクに `cc` を使います。Ubuntu では `build-essential` を入れます。 | C |
| C を含むクレート | 同じく `build-essential`。クレートによっては、`pkg-config` や開発用のパッケージも必要です。 | C |

### 4.3 Go

| 項目 | 内容 | 扱い |
|---|---|---|
| 環境変数 | データの置き場をルート内に向け、別の Go を指す変数を取り除きます。変数の一覧は、[08-tools.md](08-tools.md) の `go` の表にあります。 | A |
| バージョンの自動切り替え | `GOTOOLCHAIN=local` を設定し、Go が別のバージョンを自動でダウンロードして切り替える機能を止めます（DEC-23）。`go.mod` が、使っている Go より新しいバージョンを要求する場合は、エラーになります（9.2 節）。自動の切り替えを使う場合は、`config.toml` で `auto` に戻します（6.6 節）。 | A |
| cgo | C コンパイラーが必要です。Windows で対応しているのは MinGW-w64 の gcc です。`gcc` が PATH にないと、cgo は既定で無効になります（確認済み [147][186]）。anyver では、MinGW のツールを入れます。3.7 節の注意があります。 | C（MinGW のツールを使う場合、PC 側の準備は不要） |
| cgo に使う gcc の条件 | Go 1.25 以降は、Windows で Binutils 2.37 以降の GCC が必要です（確認済み [148]）。 | — |
| `-race` | C のツールチェーンが必要です。Windows では、MinGW-w64 のランタイム v8 以上が必要です（確認済み [149]）。 | — |
| Git | モジュールを配布元から直接取得する場合（`GOPRIVATE` など）に必要です。 | C |
| Linux での cgo | `build-essential`。 | C |

`GO111MODULE=on` は、現在の Go では既定の動作なので、設定しません。

### 4.4 Node.js

| 項目 | 内容 | 扱い |
|---|---|---|
| 環境変数 | npm のグローバルの置き場（prefix）、npm のキャッシュ、corepack がダウンロードしたものの置き場を、ルート内に向けます。変数の一覧は、[08-tools.md](08-tools.md) の `node` の表にあります。 | A |
| npm 自体の更新 | `npm install -g npm@latest` を、そのまま実行します。npm の更新通知が案内するコマンドも、そのまま働きます。更新されるのは、有効な Node.js に同梱の npm だけです。Node.js のインストール時に置くスクリプトが、行き先を変えます。仕組みと、見分けられない場合の扱いは、[08-tools.md](08-tools.md) の `node` にあります。 | B |
| yarn と corepack | yarn は、`npm install -g corepack` で入れます（yarn 1.x だけなら、`npm install -g yarn`）。`corepack enable` は、要りません（[08-tools.md](08-tools.md) の `node`。[12-ecosystem.md](12-ecosystem.md) の 3.7 節）。 | — |
| yarn のデータの置き場 | yarn 2 以降の共有のキャッシュと、yarn 1.x のグローバルのパッケージを、ルート内に向けます（`YARN_GLOBAL_FOLDER`）。yarn 1.x のキャッシュは、yarn の既定の場所に残ります。ルート内に置く設定例は、6.7 節にあります。 | A |
| pnpm | 別のツール `pnpm` です（4.14 節）。 | — |
| ネイティブ拡張のビルド（node-gyp） | Windows では、Python と、Visual Studio Build Tools（「C++ によるデスクトップ開発」のワークロード）が必要です。Linux では、Python、make、g++ が必要です（確認済み [161]）。Python は PATH から探されるので、anyver の `python` を使えます。固定したい場合は `npm_config_python` を指定します。 | C |
| 長いパス | `node_modules` は階層が深くなります（3.2 節）。 | C |

### 4.5 Python

| 項目 | 内容 | 扱い |
|---|---|---|
| 対象のバージョン | 3.11.0 以降です。Windows では、python.org が zip 形式で配布しているバージョンだけを扱います。3.10 以前は、サポートが終了しているので対応しません。Linux でも、対象をそろえます（DEC-43。選べるバージョンの詳細は [08-tools.md](08-tools.md) の `python`）。 | — |
| tkinter（Windows） | zip 形式の配布物は、調べたすべてのバージョンで tkinter、IDLE、仮想環境の機能、pip を含みます。追加の作業は不要です。3.14.7 以降と 3.15 以降は Tcl/Tk 9.0 を使い、配布物の中に `tcl` フォルダーがありません（確認済み [150][151][152]。動作は要検証 V-33）。 | — |
| tkinter（Linux） | python-build-standalone は Tcl/Tk を同梱し、画面表示用のライブラリも組み込んでいます。OS のパッケージを追加する必要はありません。表示先（X サーバー。WSL では WSLg）は必要です（確認済み [153][154][155]。動作は要検証 V-33）。 | — |
| 環境変数 | pip のキャッシュと、ユーザー単位のパッケージの置き場を、ルート内に向けます。別の Python を指す `PYTHONHOME` を取り除きます。変数の一覧は、[08-tools.md](08-tools.md) の `python` の表にあります。 | A |
| C 拡張のビルド | ビルド済みの配布物（wheel）がないパッケージを入れる場合、Windows では Visual Studio Build Tools、Linux では `build-essential` が必要です。 | C |
| 文字コード | Windows では、標準入出力を、既定で UTF-8 にします（`PYTHONIOENCODING`。3.5 節）。3.14 以前で、ファイルの読み書きの既定も UTF-8 にしたい場合は、`PYTHONUTF8=1` を指定します（6.2 節）。 | A、B |
| 仮想環境の有効化 | PowerShell では実行ポリシーの影響を受けます（3.4 節）。 | C |

### 4.6 Java

| 項目 | 内容 | 扱い |
|---|---|---|
| `JAVA_HOME` | shim が起動する `java` などのプロセスに設定します。 | A |
| `JAVA_HOME` を必要とする、shim を通らないプログラム | IDE など。`anyver exec`、`anyver env`、またはそのプログラムの設定で指定します（3.6 節）。 | D |
| インストーラーだけが行う登録 | レジストリへの登録と、`.jar` の関連付けは行われません。レジストリから JDK を探すツールは、anyver の JDK を見つけません（確認済み [164]）。 | — |
| 文字コード | Windows では、JDK 19 以降の `java`、`javac`、`jar` の出力を、既定で UTF-8 にします。`anyver exec` と `anyver env` の下では、この指定は付きません（3.5 節）。18 以前で UTF-8 を既定にしたい場合は、`JAVA_TOOL_OPTIONS` を指定します（6.3 節）。 | A、B |
| Linux での画面表示 | Swing などを使う場合、OS の画面表示用のライブラリ（`libx11-6`、`libxext6`、`libxrender1`、`libxtst6`、`libxi6`、`libfontconfig1` など）が必要です（確認済み [165]）。 | C |

### 4.7 .NET

| 項目 | 内容 | 扱い |
|---|---|---|
| 環境変数 | .NET の場所（`DOTNET_ROOT`）を設定し、データの置き場をルート内に向けます。`DOTNET_ADD_GLOBAL_TOOLS_TO_PATH=0` で、ユーザー PATH の変更を防ぎます。変数の一覧は、[08-tools.md](08-tools.md) の `dotnet` の表にあります。 | A |
| Ubuntu で必要なパッケージ | `libicu74`、`libssl3`、`libgssapi-krb5-2`、`zlib1g`、`ca-certificates`、`tzdata` など（確認済み [166]）。 | C |
| ビルドした実行ファイルの直接実行 | 3.6 節。 | D |
| 利用状況の送信、メッセージの言語 | 止めたい場合や英語にしたい場合は、`DOTNET_CLI_TELEMETRY_OPTOUT`、`DOTNET_CLI_UI_LANGUAGE` を指定します（6.5 節）。 | B |

### 4.8 CMake と Ninja

| 項目 | 内容 | 扱い |
|---|---|---|
| ジェネレーター | `-G` の指定も環境変数 `CMAKE_GENERATOR` もない場合、CMake は組み込みの既定を使います（確認済み [168]）。Visual Studio のない Windows では、使えないものが選ばれて構成に失敗することがあります（推定。要検証 V-34）。`-G Ninja` を付けるか、`CMAKE_GENERATOR` を指定します（6.4 節）。 | B |
| コンパイラー | PATH から探します。shim が見つかり、そのパスが記録されます。3.7 節の注意があります。 | — |
| MinGW 用の Makefile | `mingw32-make` と cmd を前提にします（確認済み [169]）。`mingw32-make` は WinLibs に含まれます。 | — |
| Visual C++ と Ninja | 英語以外の Visual Studio では、Ninja に追加の指定が必要になる場合があります（確認済み [170]）。CMake が生成する場合は、CMake が設定します。日本語版の Visual C++ では、anyver による出力コードページの切り替えに注意が要ります（表の下の説明）。 | B |
| コンソールの文字化け | `ninja`（1.11 以降）は、UTF-8 で出力します。shim が、実行中だけコンソールの出力コードページを切り替えます（3.5 節）。 | — |
| WinLibs に含まれる `cmake` と `ninja` | `cmake` や `ninja` のツールにもバージョンを設定している場合は、そちらが使われます（ツール名の辞書順）。 | — |
| WinLibs に含まれる `ninja` の文字コード | WinLibs に同梱の `ninja.exe` には、UTF-8 の指定が埋め込まれていません。UTF-8 で書いた `build.ninja` の、日本語を含むコマンドが、正しく実行されませんでした（実機で確認。WinLibs 15.1.0）。`ninja` のツールにも、バージョンを設定しておきます（[08-tools.md](08-tools.md) の `ninja`）。 | — |

**日本語版の Visual C++ と Ninja**

- CMake は、コンパイラーが出力する目印の文字列を、構成のときのコンソールの出力コードページで記録します（確認済み [264]）。
- anyver は、`ninja` の実行中だけ、出力コードページを 65001 にします。日本語版の Visual C++ では、ビルドのときに文字列が一致せず、ヘッダーの依存関係の検出が働かなくなるおそれがあります（推定。要検証 V-48）。
- その場合は、`config.toml` で `ninja` の切り替えを無効にするか、`VSLANG=1033` でコンパイラーのメッセージを英語にします（6.4 節）。
- GCC（MinGW のツール）では、起こりません。

### 4.9 WinLibs

ツール `winlibs` の前提と設定です。LLVM を含む配布物（`winlibs-llvm`）は、4.10 節に書きます。

| 項目 | 内容 | 扱い |
|---|---|---|
| 置き場所 | 空白を含まないパス（3.1 節）。 | C |
| 種類 | C ランタイム（UCRT、MSVCRT）とスレッドの方式（posix、mcf、win32）の組み合わせがあります。配布元は、Windows 10 以降に UCRT と posix を勧めています（確認済み [142]）。`winlibs` では、種類がバージョンの文字列に含まれます。バージョンを省略すると、通常、posix・UCRT のものが入ります。win32 は、対象にしません（[08-tools.md](08-tools.md) の `winlibs`）。 | — |
| 含まれるコマンド | `gcc`、`g++`、`gdb`、`mingw32-make`、`windres`、`cmake`、`ninja`、`ccache` など（配布物の一覧で確認済み。実機で確認）。同梱の `cmake` と `ninja` の注意は、4.8 節にあります。 | — |
| PC 全体への設定 | PC 全体に設定しておくことを勧めます（オプションなしの `anyver use winlibs` で入れれば、そうなります。3.7 節）。 | — |
| ビルドした実行ファイルの直接実行 | 3.6 節。 | D |
| コンソールの文字化け | GCC（13 以降）は、UTF-8 で出力します。GCC のコマンドに限り、shim が、実行中だけコンソールの出力コードページを切り替えます。`mingw32-make`、`ld`、`gdb` は、対象にしません（3.5 節、[08-tools.md](08-tools.md) の `winlibs`）。 | — |
| LLVM を含む配布物 | WinLibs には、`clang` や `libclang.dll` を加えた配布物もあります（確認済み [246]）。別のツール `winlibs-llvm` として扱います（4.10 節）。 | — |

### 4.10 `winlibs-llvm`（LLVM を含む WinLibs）

| 項目 | 内容 | 扱い |
|---|---|---|
| 入手 | Clang と libclang は、Windows では、LLVM を含む WinLibs（`winlibs-llvm`）で入れます。Linux では、OS のパッケージを使います。公式の LLVM の配布物は、扱いません。Windows 向けの公式の Clang は、Visual Studio Build Tools と Windows SDK がないと、リンクに失敗するためです（確認済み [182]。[08-tools.md](08-tools.md) の 8.1 節、DEC-62）。 | — |
| `winlibs` との関係 | `winlibs-llvm` は、`winlibs` の内容に LLVM を加えたものです。**どちらか一方だけを設定します。** 両方を設定した場所では、`gcc` などは `winlibs` のもの、`clang` などは `winlibs-llvm` のものが使われます（`doctor` の D-14 が知らせます）。4.9 節の内容（置き場所、PC 全体への設定、文字化け、ビルドした実行ファイルの実行）は、`winlibs-llvm` にも当てはまります。 | — |
| 既定のリンク先 | この配布物の Clang は、GCC の標準ライブラリを使うように作られています（確認済み [290][293]）。同梱の GNU のリンカーでリンクされ、`libstdc++-6.dll` を使う実行ファイルができた、という報告があります（確認済み [292]）。Visual Studio Build Tools は、不要な見込みです（要検証 V-50）。 | — |
| MinGW の場所 | Clang は、MinGW のヘッダーとライブラリを、`--sysroot` の指定、自分の置き場所の隣、PATH で見つけた `x86_64-w64-mingw32-gcc` の 2 つ上のフォルダー、の順に探します（確認済み [257]）。shim は、インストール先にある本物の `clang.exe` を起動するので、自分の隣にある MinGW が見つかる見込みです（推定。要検証 V-50）。 | — |
| libclang の場所 | `LIBCLANG_PATH` を、インストール先の `bin` に設定します。この変数は、`clang` などの `winlibs-llvm` 自身のコマンドにしか渡りません。cargo に渡すには `anyver exec` を使います（5 節）。 | A、D |
| 公開の頻度 | LLVM を含む配布物は、毎回は公開されていません。2025 年に一度止まり、2026-10-18 に再開しました（確認済み [289][291]）。`winlibs-llvm` の最新版の GCC が、`winlibs` の最新版より古い時期があり得ます。 | — |
| コンソールの文字化け | Clang は、コンソールへは Unicode の API で書くので、切り替えの対象にしません（3.5 節）。GCC のコマンドは、`winlibs` と同じ扱いです。 | — |

### 4.11 Gradle のラッパー（Java、Android、Flutter のプロジェクト）

anyver は、Gradle と Kotlin のコンパイラーを扱いません（DEC-59。[08-tools.md](08-tools.md) の 8.1 節）。プロジェクトに含まれるラッパーを使います。ラッパーのファイルは、Windows が `gradlew.bat`、Linux が `gradlew` です。

| 項目 | 内容 | 扱い |
|---|---|---|
| Gradle のバージョン | ラッパーが、プロジェクトの指定する Gradle を、自分でダウンロードして使います（確認済み [240]）。 | — |
| JDK | ラッパーは、`JAVA_HOME` があればその JDK を、なければ PATH の `java`（anyver の shim）を使います（確認済み [241]）。PC に、別の JDK を指す `JAVA_HOME` がある場合は、そちらが使われます。anyver の JDK を使わせるには、`anyver exec` で実行するか、`JAVA_HOME` を外します。`exec` の書き方は、Windows が `anyver exec -- .\gradlew.bat ...`、Linux が `anyver exec -- ./gradlew ...` です。 | D |
| Gradle と JDK の組み合わせ | Gradle のバージョンごとに、動かせる JDK の範囲が決まっています（確認済み [173]）。プロジェクトの `.anyver` に、合う `java` のバージョンを書きます。 | — |
| ビルドに使う JDK の自動検出（ツールチェーン） | Gradle が自動で探す場所に、anyver のフォルダーは含まれません。プロジェクトの `gradle.properties` の `org.gradle.java.installations.paths` などで指定します（確認済み [174]）。 | — |
| ダウンロード先 | ラッパーは shim を通らないので、既定の場所（ユーザーフォルダーの `.gradle`）が使われます。環境変数 `GRADLE_USER_HOME` で変えられますが、anyver は設定しません（[08-tools.md](08-tools.md) の「既知の残留」）。 | — |
| 文字コード | ビルド用のプロセスの文字コードは、プロジェクトの `gradle.properties` で指定します。`anyver exec` の下で動かした場合、`java` の出力を UTF-8 にする指定は付きません（どちらも 3.5 節）。 | — |

### 4.12 Dart と Flutter

| 項目 | 内容 | 扱い |
|---|---|---|
| Git | Flutter は、実行時に git コマンドを使います。Windows では Git for Windows が必要です（確認済み [177]）。 | C |
| 置き場所 | 空白と特殊文字を含まないパス（3.1 節）。 | C |
| 開発者モード | プラグインを含むプロジェクトを Windows でビルドする場合に必要です（3.3 節）。 | C |
| Windows 向けのアプリのビルド | Visual Studio Build Tools（「C++ によるデスクトップ開発」のワークロード）が必要です（確認済み [180]）。 | C |
| Linux 向けのアプリのビルド | `clang`、`cmake`、`ninja-build`、`pkg-config`、`libgtk-3-dev` などが必要です（確認済み [181]）。 | C |
| Android SDK の場所 | Flutter は、自身の設定、`ANDROID_HOME`、PATH 上の `adb` の場所などから SDK を探します（確認済み [179]）。PATH 上の `adb` は shim なので、場所の推測は働きません。`flutter config --android-sdk <場所>` で指定するか、`anyver exec -- flutter ...` で実行します。場所は `anyver where android-sdk` で得られます。 | D |
| JDK の場所 | `flutter config --jdk-dir <場所>` で指定するか、`anyver exec -- flutter ...` で実行します。場所は `anyver where java` で得られます。 | D |
| 同梱の Dart | Flutter は Dart を含みます。`dart` と `flutter` の両方にバージョンを設定した場合の扱いは、[08-tools.md](08-tools.md) の `dart` に書きます。 | — |
| pub のキャッシュ | `dart` と `flutter` は、それぞれ自分のデータフォルダーに、pub のキャッシュ（`PUB_CACHE`）を置きます。置き場は、2 つのツールで別です。`dart pub global activate` と `flutter pub global activate` で入れたコマンドは、それぞれの共有フォルダーに入り、shim になります。`dart` と `flutter` の両方が有効な場所では、`anyver exec` と `anyver env` の下の `PUB_CACHE` は、`dart` の値になります（ツール名の辞書順）。定義は、[08-tools.md](08-tools.md) の `dart` と `flutter` にあります（推定。要検証 V-53。PK-28）。 | A |

### 4.13 Android SDK

| 項目 | 内容 | 扱い |
|---|---|---|
| `ANDROID_HOME` | shim が起動する SDK のコマンド（`sdkmanager`、`adb` など）に設定します。 | A |
| 必要なツール | SDK のコマンドには、`java` が必要です（マニフェストの `requires`）。`java` にバージョンが設定されていない場所では、`doctor` の D-21 が知らせます。 | — |
| SDK のコマンドが使う JDK | SDK のコマンドでは、`JAVA_HOME` を取り除きます。JDK は、PATH の `java`（shim）で決まるので、その場所の `java` の設定のバージョンが使われます（[08-tools.md](08-tools.md) の `android-sdk`。推定。要検証 V-54）。`anyver exec` と `anyver env` では、`java` が有効であれば、`JAVA_HOME` は設定されます（3.6 節。DEC-68）。 | A |
| Gradle でのビルド | Android 用の Gradle のプラグインは、`ANDROID_HOME`、またはプロジェクトの `local.properties` の `sdk.dir` から SDK を探します。Gradle のラッパーは shim を通らないので、`ANDROID_HOME` は設定されません。`local.properties` に書くか、`anyver exec` で実行します（書き方は 4.11 節）。 | D |
| ライセンスへの同意 | `sdkmanager --licenses` を実行します（確認済み [183]）。 | C |
| 置き場所 | 空白を含まないパス（3.1 節）。 | C |
| エミュレーター | Windows では、OS の仮想化の機能（Windows ハイパーバイザー プラットフォーム）を有効にする必要があります。Linux では KVM が必要です（確認済み [185]）。 | C |
| 配布元の移行 | 配布元は、`sdkmanager` を非推奨とし、新しいコマンドへの移行を案内しています（確認済み [183]）。フェーズ 5 で対応するときに、配布物を確かめます（要検証 V-17）。 | — |

### 4.14 pnpm

| 項目 | 内容 | 扱い |
|---|---|---|
| 対象 | pnpm 12 以降です。Node.js がなくても動く、ネイティブの実行ファイルです。11 以前を指定しているプロジェクトでは、pnpm 12 が、その版を自分で取得して実行します（[08-tools.md](08-tools.md) の `pnpm`）。 | — |
| 環境変数 | pnpm のデータの置き場（ストア、グローバルに入れたパッケージ、キャッシュ、状態）を、ルート内に向けます。pnpm の更新の通知を止めます。変数の一覧は、[08-tools.md](08-tools.md) の `pnpm` の表にあります。 | A |
| ストアの場所 | ルートと同じドライブにあるプロジェクトのストアは、ルート内に入ります。別のドライブにあるプロジェクトのストアは、そのドライブの直下の `.pnpm-store` に作られ、ルートを削除しても残ります。pnpm が、ハードリンクを作れる場所を選ぶためです。場所を固定する設定例は、6.7 節にあります。 | A |
| ハードリンクとジャンクション | pnpm は、ハードリンクとジャンクションを使います。どちらも、管理者権限と開発者モードが要りません（確認済み [37]。実機で確認）。 | — |
| Node.js | pnpm が実行するスクリプトの中の `node` は、shim を通ります。Node.js を使うプロジェクトでは、`anyver use node` も実行しておきます。 | — |
| プロジェクトが指定する版への切り替え | pnpm は、プロジェクトの `packageManager` に書かれた版へ、自分で切り替えます。`devEngines.runtime` の指定があれば、Node.js も自分で入れます。anyver は、どちらも止めません。止める設定例は、6.7 節にあります。 | B |
| `pnpm add -g` | shim 経由では、エラーになります。`anyver exec -- pnpm add -g <パッケージ>` で実行します。 | D |
| 使わないコマンド | `pnpm self-update`、`pnpm setup`、`pnpm runtime set` は、使いません。更新は、`anyver use pnpm <バージョン>` で行います（[12-ecosystem.md](12-ecosystem.md) の 3.7 節）。 | — |
| ほかの方法で入れた pnpm | `npm install -g pnpm`、corepack、pnpm の公式のスクリプトで入れた pnpm がある場合の動きは、[12-ecosystem.md](12-ecosystem.md) の 3.8 節にあります。 | — |

## 5. ツールを組み合わせる場合

shim は、起動するツール自身の環境変数だけを設定します。別のツールの環境変数や、本物のフォルダーが必要な組み合わせでは、`anyver exec`（1 回の実行）または `anyver env`（シェルへの取り込み）を使います。どちらも、その場所で有効な全ツールの環境変数と、本物のフォルダーを含む PATH を用意します。

`exec` と `env` の規則は、[04-cli.md](04-cli.md) の `exec` と `env` に定義します。この節に関係する規則は、次の 3 つです。

- **環境変数の合成**: 複数のツールが同じ変数を定義している場合、値を設定する指定が、取り除く指定（空の値）に優先します（DEC-68）。`java` と `android-sdk` の両方が有効な場所でも、`JAVA_HOME` は設定されます。
- **コマンドの探し方**: `exec` は、コマンドを、PATH から、`.exe`、`.com`、`.cmd`、`.bat` の順で探します（shim の素通しと同じ順。DEC-69）。名前に区切り文字（`\`、`/`）を含む場合は、PATH を探さず、そのパスに、同じ順で拡張子を補って探します。Windows の Gradle のラッパーは、`.\gradlew.bat` と書きます（`.\gradlew` と書いた場合も、`gradlew.bat` が使われます）。
- **`launch` と `console_utf8`**: `exec` と `env` の下では、本物のフォルダーが PATH に入り、ツールの本物が直接動きます。本物のフォルダーで見つかるコマンドには、`launch` の指定は付きません（DEC-69）。JDK 19 以降の `java` の、出力を UTF-8 にする指定が、これに当たります。本物のフォルダーに実行ファイルがないコマンド（Windows の `npm`、`pip` など）は、shims フォルダーで見つかり、shim を通るので、`launch` のとおりに起動されます（[04-cli.md](04-cli.md) の `exec`）。コンソールの出力コードページは、対象のツールに `console_utf8` の指定が 1 つでもあれば、`exec` が実行中だけ切り替えます。`env` は、切り替えません（どちらも 3.5 節）。

| 組み合わせ | 必要なもの | shim だけで動くか | 方法 |
|---|---|---|---|
| `cargo` と、C を含むクレート | `gcc` | 動きます（MinGW のツールを設定している場合）。 | — |
| `cargo` と、bindgen を使うクレート | libclang（`winlibs-llvm`）の場所と、それが依存する DLL のフォルダー | 動かない見込みです（[08-tools.md](08-tools.md) の `winlibs-llvm`）。 | `anyver exec -- cargo build`（`winlibs-llvm` の `LIBCLANG_PATH` が渡り、`bin` フォルダーが PATH に入ります。推定。要検証 V-50）。 |
| `go` と cgo | `gcc` | 動きます（MinGW のツールを設定している場合）。 | — |
| `cmake`、`ninja`、`gcc` | — | 動きます。 | ジェネレーターを指定します（4.8 節）。大量にコンパイルする場合は、`anyver exec -- ninja` が速くなります。 |
| `clang`（`winlibs-llvm`）でのビルド | MinGW のヘッダーとライブラリの場所 | 動く見込みです（Clang が、自分の隣から見つけます。4.10 節。要検証 V-50）。 | — |
| Gradle のラッパーと JDK | `java` | 動きます（別の JDK を指す `JAVA_HOME` が、PC にない場合）。 | 4.11 節。 |
| Gradle のラッパー（Android のビルド）と Android SDK | `ANDROID_HOME` | 動きません。 | `local.properties`、または `anyver exec -- .\gradlew.bat ...`（Linux では `anyver exec -- ./gradlew ...`）。 |
| `flutter` と Android SDK、JDK | SDK と JDK の場所 | 動きません。 | `flutter config`、または `anyver exec -- flutter ...`。 |
| `npm` のネイティブ拡張と `python` | `python` | 動きます。 | — |
| `pip` でのビルドと、`cargo` や `cmake` | 各コマンド | 動きます。 | — |
| MinGW でビルドした実行ファイルの実行 | DLL のフォルダー | 動かないことがあります（3.6 節）。 | `-static`、または `anyver exec -- <実行ファイル>`。 |
| .NET でビルドした実行ファイルの実行 | `DOTNET_ROOT` | 動かないことがあります（3.6 節）。 | `dotnet run`、または `anyver exec -- <実行ファイル>`。 |
| IDE（Java の拡張機能など） | `JAVA_HOME` など | 動きません。 | IDE の設定、または `anyver exec -- code .`（[12-ecosystem.md](12-ecosystem.md) の 4 節）。 |

- 「動きます」は、プロジェクトの外のフォルダーから呼ばれた場合も含みます（設定の引き継ぎ。[03-architecture.md](03-architecture.md) の 3 節）。
- anyver を使った実機での確認は、どの行も行っていません（確認の区分は、推定です）。各ツールを実装するフェーズで、すべての行を確かめます（要検証 V-36。`winlibs-llvm` の 2 行は V-50）。

## 6. `config.toml` の設定例

利用者が必要に応じて書く設定です。`<ルート>/config/config.toml` に書きます。項目の定義は、[04-cli.md](04-cli.md) の 7 節にあります。

- 値には、マニフェストの `[env]` と同じ置換（`{data_dir}`、`{cache_dir}` など）を使えます。
- `env` と `console_utf8` の変更は、その後に行うインストールと `anyver reshim` から反映されます。
- `options` の変更は、その後に行うインストールにだけ反映されます。インストール済みのバージョンは、入れたときの値を使い続けます。
- **例は、目的ごとに分けてあります。必要な例だけを写してください。** すべてを写すと、Rust が msvc 版になり、cgo とコードページの切り替えが止まります。
- 同じ表（`[tools.python.env]` など）の例を 2 つ以上使う場合は、表の見出しを 1 回だけ書き、その下に行をまとめます。TOML では、同じ表を 2 回書けません。

| 節 | 例 | 使う場面 | 反映される時期 |
|---|---|---|---|
| 6.1 | Rust: sccache | コンパイル結果を再利用して、ビルドを速くする。 | インストール、`reshim` |
| 6.1 | Rust: msvc 版 | PC 全体で、msvc 版の Rust を使う。 | インストールだけ |
| 6.2 | Python: `PYTHONUTF8` | Python 3.14 以前で、ファイルの読み書きの既定も UTF-8 にする。 | インストール、`reshim` |
| 6.2 | Python: 標準入出力を戻す | anyver の既定の指定（UTF-8）をやめる。 | インストール、`reshim` |
| 6.2 | Python: uv | `pip install uv` で入れた uv の置き場を、ルート内にする。 | インストール、`reshim` |
| 6.3 | Java: `JAVA_TOOL_OPTIONS` | JDK 18 以前で、既定の文字コードを UTF-8 にする。 | インストール、`reshim` |
| 6.4 | CMake: ジェネレーター | 既定のジェネレーターを Ninja にする。 | インストール、`reshim` |
| 6.4 | コードページの切り替えをやめる | `ninja` や GCC の実行中に、コンソールの出力コードページを変えさせない。 | インストール、`reshim` |
| 6.4 | `VSLANG` | 日本語版の Visual C++ を、CMake と Ninja で使う。 | インストール、`reshim` |
| 6.5 | .NET | 利用状況を送信しない。メッセージを英語にする。 | インストール、`reshim` |
| 6.6 | Go: cgo | cgo を使わない。 | インストール、`reshim` |
| 6.6 | Go: `GOTOOLCHAIN` | Go 自身の、バージョンの自動切り替えを使う。 | インストール、`reshim` |
| 6.7 | yarn: キャッシュの置き場 | yarn 1.x のキャッシュも、ルート内に置く。または、yarn の置き場を、ルート内に向けない。 | インストール、`reshim` |
| 6.7 | pnpm: ストアの場所 | ストアを、必ずルート内に置く。 | インストール、`reshim` |
| 6.7 | pnpm: 自動の切り替え | pnpm 自身の、版の切り替えと、Node.js の導入を止める。 | インストール、`reshim` |

### 6.1 Rust

sccache でコンパイル結果を再利用する場合です。先に `cargo install sccache` を実行しておきます。

```toml
[tools.rust.env]
RUSTC_WRAPPER = "sccache"
SCCACHE_DIR = "{cache_dir}/sccache"
```

msvc 版を既定にする場合です。Visual Studio Build Tools が必要です（4.1 節）。この設定の後にインストールする Rust に、反映されます。インストール済みのバージョンを msvc 版に変える場合は、この設定を書いた後で、`anyver uninstall rust <バージョン>` と `anyver install rust <バージョン>` を実行して、入れ直します。設定を書いただけでは、変わりません（4.1 節）。gnu 版に戻す手順は、9.2 節にあります。

```toml
[tools.rust.options]
host = "x86_64-pc-windows-msvc"
```

### 6.2 Python

Python 3.14 以前で、ファイルの読み書きの既定も UTF-8 にする場合です。標準入出力は、この設定がなくても、既定で UTF-8 になっています（3.5 節）。

```toml
[tools.python.env]
PYTHONUTF8 = "1"
```

標準入出力を、システムの文字コードに戻す場合です。空の値は、anyver の既定の指定を取り除きます。

```toml
[tools.python.env]
PYTHONIOENCODING = ""
```

`pip install uv` で入れた uv を使う場合です。キャッシュをルート内に置き、Python を自動ではダウンロードさせません。

```toml
[tools.python.env]
UV_CACHE_DIR = "{cache_dir}/uv"
UV_PYTHON_DOWNLOADS = "manual"
```

- uv の例は、同梱しない単体のコマンドのための例です（[08-tools.md](08-tools.md) の 8.2 節）。`pip install uv` で入れた `uv` が、`python` の環境変数で起動されることを前提にしています。
- uv の変数の意味は確認済みですが [253][254][255]、anyver の下での動きは確かめていません（要検証 V-46）。

### 6.3 Java

JDK 18 以前で、既定の文字コードを UTF-8 にする場合です。

```toml
# ソースファイルの読み方も変わる。
# 実行のたびに「Picked up JAVA_TOOL_OPTIONS」と表示される
[tools.java.env]
JAVA_TOOL_OPTIONS = "-Dfile.encoding=UTF-8"
```

- **この設定は、すべてのバージョンの JDK に付きます。** `config.toml` の設定は、JDK のバージョンで分けられません。JDK 19 以降だけを使う場合は、書きません（標準出力と標準エラー出力は、既定で UTF-8 になっています）。
- **JDK 19 以降の、既定の指定を外す場合**: 既定の指定は、マニフェストの `launch` で行っているので、`config.toml` では外せません。マニフェストを手元で上書きし、`launch` と `console_utf8` の両方を外します（[07-manifest.md](07-manifest.md) の 2 節）。`config.toml` で `console_utf8` だけを空にすると、コードページ 932 のコンソールで文字化けします（3.5 節）。

### 6.4 CMake、Ninja、MinGW のツール

既定のジェネレーターを Ninja にする場合です（4.8 節）。

```toml
[tools.cmake.env]
CMAKE_GENERATOR = "Ninja"
```

`ninja` の実行中の、コンソールの出力コードページの切り替えをやめる場合です。

```toml
[tools.ninja]
console_utf8 = []
```

GCC のコマンドの切り替えをやめる場合です。`winlibs-llvm` を使っている場合は、見出しを `[tools.winlibs-llvm]` にします。

```toml
[tools.winlibs]
console_utf8 = []
```

日本語版の Visual C++ を、CMake と Ninja で使う場合です。コンパイラーのメッセージを英語にします。`cmake` と `ninja` の両方に書きます。

```toml
[tools.cmake.env]
VSLANG = "1033"

[tools.ninja.env]
VSLANG = "1033"
```

- `VSLANG` の効果は、公式の文書では確かめていません（要検証 V-48）。
- 日本語版の Visual C++ の問題は、`ninja` の切り替えをやめる設定でも避けられます（4.8 節）。どちらか一方を使います。

### 6.5 .NET

利用状況を送信しない場合と、メッセージを英語にする場合です。

```toml
[tools.dotnet.env]
DOTNET_CLI_TELEMETRY_OPTOUT = "1"
DOTNET_CLI_UI_LANGUAGE = "en"
```

### 6.6 Go

cgo を使わない場合です（3.7 節）。

```toml
[tools.go.env]
CGO_ENABLED = "0"
```

`go.mod` の要求に合わせて、Go が別のバージョンを自動でダウンロードして切り替える機能を使う場合です。anyver が選んだバージョンと、実際に動くバージョンが食い違うことがあります（[08-tools.md](08-tools.md) の `go`）。

```toml
[tools.go.env]
GOTOOLCHAIN = "auto"
```

### 6.7 yarn と pnpm

yarn 1.x のキャッシュも、ルート内に置く場合です。**yarn 1.x だけを使う PC に向きます。** yarn 2 以降も同じ変数を読むので、キャッシュをプロジェクトの中（`.yarn/cache`）に置く設定のプロジェクトでは、キャッシュの行き先が、ここに変わります（[08-tools.md](08-tools.md) の `node`。DEC-72）。

```toml
[tools.node.env]
YARN_CACHE_FOLDER = "{cache_dir}/yarn"
```

yarn のデータの置き場を、ルート内に向けない場合です。anyver 以外の方法で入れた yarn（2 以降）と併用していて、キャッシュの場所をそろえたいときに使います（[12-ecosystem.md](12-ecosystem.md) の 3.8 節）。空の値は、その変数を取り除く指定です。

```toml
[tools.node.env]
YARN_GLOBAL_FOLDER = ""
```

pnpm のストアを、必ずルート内に置く場合です。ルートと別のドライブにあるプロジェクトでは、ハードリンクの代わりにコピーになり、インストールが遅くなり、ディスクを多く使います（[08-tools.md](08-tools.md) の `pnpm`）。

```toml
[tools.pnpm.env]
PNPM_CONFIG_STORE_DIR = "{data_dir}/store"
```

pnpm が、プロジェクトの `packageManager` に書かれた版へ、自分で切り替えないようにする場合です。anyver が選んだ版の pnpm が、そのまま動きます（確認済み [300]。anyver の下での動きは、要検証（V-58））。

```toml
[tools.pnpm.env]
PNPM_CONFIG_PM_ON_FAIL = "ignore"
```

pnpm が、プロジェクトの `devEngines.runtime` の指定で、Node.js を自分で入れないようにする場合です。スクリプトは、anyver が選んだ Node.js で動きます（確認済み [300]。変数の名前と、anyver の下での動きは、要検証（V-58））。

```toml
[tools.pnpm.env]
PNPM_CONFIG_RUNTIME_ON_FAIL = "ignore"
```

- `YARN_` で始まる変数は、yarn 2 以降の設定にある名前だけを書きます。知らない名前があると、yarn 2 以降が、エラーで止まります（[08-tools.md](08-tools.md) の `node`）。
- npm 向けの名前（`npm_config_` で始まる名前）で、pnpm や yarn の設定を書かないでください。npm 11.2 以降が、知らない設定として警告を表示します。npm は、次のメジャーバージョンでエラーにする、としています（確認済み [304]）。

## 7. 案内と診断

### 7.1 インストール後の案内

マニフェストの `[notes]`（[07-manifest.md](07-manifest.md) の 4.9 節）に書いた文を、`anyver install` と `anyver use` が、そのツールのバージョンを新しくインストールしたときに表示します。

**同梱のマニフェストで `[notes]` を書くのは、次の表のツールと OS だけです。** 表にないツール（`go`、`node`、`python`、`java`、`cmake`、`ninja`、`pnpm`、`dart`）と、表にない OS には、`[notes]` を書きません。

- 書くのは、入れた直後の基本の操作に関わる前提（扱いが C のもの）と、見落としやすい設定です。1〜3 行で書きます。
- 特定の使い方をするときだけ必要になる前提は、`[notes]` に書かず、説明書と 9 節の表で案内します。node-gyp や Python の C 拡張のビルドに必要な Visual Studio Build Tools、Go が使う Git、Java の Linux での画面表示、CMake のジェネレーターが、これに当たります。
- 文面（`en` と `ja`）は、[08-tools.md](08-tools.md) の各ツールの節が正です。`rust` の文面は、[07-manifest.md](07-manifest.md) の 8 節の Rust のマニフェストの例にあります。ツールを実装するフェーズで、実機の結果に合わせて直します。

| ツール | OS | 案内する内容 |
|---|---|---|
| `rust` | Windows | C や C++ を含むクレートには `winlibs` が必要なこと。`winlibs` は、PC 全体に設定したままにすること。`clang` や libclang も使う場合は、代わりに `winlibs-llvm` を入れること。 |
| `rust` | Linux | リンクに C コンパイラーが必要なこと（`build-essential`）。 |
| `winlibs` | Windows | PC 全体に設定しておくことを勧めること（`anyver use winlibs <入れたバージョン>`。`-l` は付けない）。 |
| `winlibs-llvm` | Windows | PC 全体に設定しておくことを勧めること。`winlibs` を設定している場合は、外すこと（`anyver unuse winlibs`）。libclang を使うビルドは、`anyver exec` で実行すること。 |
| `dotnet` | Linux | 必要な OS のパッケージ。 |
| `flutter` | Windows、Linux | Git が必要なこと。Windows では、プラグインを使う場合に開発者モードが必要なこと。 |
| `android-sdk` | Windows、Linux | ライセンスへの同意の方法。Gradle のラッパーや Flutter から使うときの方法（5 節）。 |

- `rust` の Windows 向けの案内は、gnu のホストを前提にした内容です。ホストが msvc の場合も、同じ文を表示します。案内の出し分けは、行いません（仕様を増やさないためです）。
- `rust` では、内蔵処理 `rustup` が、cargo の設定ファイルを作った場合に、その場所と内容を知らせる 1 文を、案内の後に加えます。この文は、`[notes]` の文ではありません。文面は、[08-tools.md](08-tools.md) の `rust` の「cargo の設定ファイル」にあります。

### 7.2 診断

`anyver doctor` の検査項目のうち、この資料に関係するものです。定義は [06-shell-integration.md](06-shell-integration.md) の 8 節にあります。

| 番号 | 検査 | この資料の節 |
|---|---|---|
| D-01 | ルートのパスに、空白または非 ASCII 文字が含まれる。 | 3.1 節 |
| D-05 | プロファイルのブロックを加えてある PowerShell で、実行ポリシーにより、プロファイルが読み込まれない。 | 3.4 節、9.1 節 |
| D-14 | 同じコマンドを持つ複数のツールに、バージョンが設定されている（`winlibs` と `winlibs-llvm` の両方を設定した場合など）。 | 4.10 節 |
| D-20 | ツール用の環境変数が、現在のシェルにある（`RUSTFLAGS` がある場合は、cargo の設定ファイルのリンカーのオプションが使われない。`PNPM_HOME` がある場合は、ほかの方法で入れた pnpm と置き場が分かれるか、`pnpm setup` を実行した可能性がある）。 | 4.1 節、4.14 節 |
| D-21 | 必要なツール（マニフェストの `requires`）に、バージョンが設定されていない。 | 4.13 節 |
| D-22 | gnu の Rust が有効な場所で、PATH に MinGW のリンカーがあるのに、MinGW のツールのバージョンが設定されていない。 | 3.7 節、4.1 節 |
| D-23 | Windows の長いパスが有効になっていない。 | 3.2 節 |
| D-24 | 共有フォルダーに、ツール本体のコマンドと同じ名前のコマンドがある（見分けられない形で `npm install -g npm` を実行した場合。ツール `pnpm` があるのに、`npm install -g pnpm`、`pnpm self-update`、corepack で pnpm を入れた場合など）。 | 4.4 節、4.14 節、9.1 節 |
| D-25 | shims フォルダーに、anyver が作っていないファイルがある（`corepack enable` を実行した場合など）。 | 4.4 節、9.1 節 |

Visual Studio Build Tools、Git、開発者モード、OS のパッケージの有無は、`doctor` では検査しません。検査の対象と方法が多岐にわたり、仕様が膨らむためです。各ツールが持つ診断（`flutter doctor`、`dotnet --info` など）を使います。

## 8. 試験と検証

この資料の内容は、各ツールを実装するフェーズで、次の試験と検証項目によって確かめます。番号の定義は、次の資料にあります。実施するフェーズは、[10-roadmap.md](10-roadmap.md) の受け入れ基準に示します。

- PK と VC（実機での試験）: [12-ecosystem.md](12-ecosystem.md) の 5 節と 6 節
- S（shim のテスト項目）: [05-shim.md](05-shim.md) の 13 節
- I（組み込みのテスト項目）: [06-shell-integration.md](06-shell-integration.md) の 11 節
- V（検証項目）: [11-decisions.md](11-decisions.md) の 4 節

| 対象 | この資料の節 | 試験 | 検証項目 |
|---|---|---|---|
| ルートのパスの注意 | 3.1 節 | I-12 | — |
| 導入と取り除き、実行ポリシー、権限 | 3.4 節、3.8 節 | I-13、I-14、I-15、I-16、I-17、I-18、I-19 | V-37、V-38、V-39、V-40、V-41 |
| 文字コード（コンソールへの表示、パイプへの出力） | 3.5 節 | PK-25、PK-26、S-22、S-23 | V-47、V-48、V-49 |
| shim が常に PATH にあることの影響 | 3.7 節 | PK-13、PK-22 | V-32 |
| Rust と MinGW のツール、cargo の設定ファイル | 4.1 節 | PK-21、PK-22 | V-31、V-32 |
| gnu の Rust の成果物のデバッグ | 4.1 節 | VC-14 | — |
| Go の cgo と MinGW のツール | 4.3 節 | PK-13 | V-32 |
| npm の更新 | 4.4 節 | PK-20 | V-30、V-43 |
| yarn と corepack（入れ方、データの置き場） | 4.4 節 | PK-23 | V-44、V-60 |
| pnpm（置き場、ストアの場所、ほかの方法で入れた pnpm との共存） | 4.14 節、[12-ecosystem.md](12-ecosystem.md) の 3.8 節 | PK-29、PK-30 | V-56、V-57、V-58、V-59 |
| tkinter | 4.5 節 | PK-19 | V-33 |
| .NET のツールと、ビルドした実行ファイルの実行 | 3.6 節、4.7 節 | PK-27 | — |
| CMake のジェネレーター | 4.8 節 | — | V-34 |
| 日本語版の Visual C++ と Ninja | 4.8 節 | — | V-48 |
| CMake Tools の拡張機能（VS Code） | 4.8 節、[12-ecosystem.md](12-ecosystem.md) の 4.3 節 | VC-15 | — |
| `winlibs-llvm`（Clang でのビルド、libclang を使うビルド） | 4.10 節、5 節 | — | V-50 |
| Dart と Flutter のグローバルのコマンド、pub のキャッシュ | 4.12 節 | PK-28 | V-53 |
| Android SDK のコマンドが使う JDK | 4.13 節 | — | V-54 |
| Android SDK の配布元の移行 | 4.13 節 | — | V-17 |
| ツール自身が持つ、更新や切り替えのコマンド | [12-ecosystem.md](12-ecosystem.md) の 3.7 節 | PK-23、PK-24、PK-29 | V-13、V-17、V-44、V-45、V-58、V-59 |
| 5 節の組み合わせ | 5 節 | — | V-36（`winlibs-llvm` の 2 行は V-50） |
| 同梱しない単体のコマンド（uv の設定例） | 6.2 節 | — | V-46 |
| 9 節の症状と対処 | 9 節 | — | —（下の説明） |

- **結果の記録**: 検証項目の結果は、[11-decisions.md](11-decisions.md) の 4.1 節の表の「結果」の欄に書きます。あわせて、この資料の該当する節を、結果に合わせて直します。[10-roadmap.md](10-roadmap.md) の受け入れ基準が「結果を 13 に記録してある」としている項目（3.5 節、4.1 節、4.8 節、4.10 節、5 節）は、その節に結果を書きます。PK-27 の (2) の結果（.NET の実行ファイルを直接実行した場合）は、3.6 節に書きます。
- **5 節の組み合わせ**: 各ツールを実装するフェーズで、表のすべての行を確かめ、結果を 5 節に書きます。
- **9 節の症状と対処**: 検証項目の番号は、ありません。各ツールを実装するフェーズで、実際の表示を確かめ、表を直します。説明書を書くとき（フェーズ 2b）に、その時点で実装済みのツールの行を確かめます。

## 9. 症状から探す

初めて開発環境を作る人がつまずきやすい症状と、anyver での原因と対処をまとめます。利用者向けの説明書に、この表を載せます（[01-requirements.md](01-requirements.md) の FR-26。DEC-56）。

- エラーの文言は、ツールのバージョンによって変わります。この表の症状は、趣旨を書いたものです（推定を含みます）。各ツールを実装するフェーズで、実際の表示を確かめて、表を直してください（8 節）。
- anyver の shim が表示するメッセージは、[05-shim.md](05-shim.md) の 7.3 節の文言で引用します。日本語と英語があり、出力先が端末でない場合は、英語になります（05 の 7.2 節）。ほかのプログラムが出力を取り込んで表示する場合（Rust のリンクの失敗など）が、これに当たります。
- 対処の中の `<入れてあるバージョン>` は、`anyver list <ツール>` で確かめます。`anyver use <ツール>` のバージョンを省略すると、おすすめのバージョンが選ばれます。おすすめの定めがないツール（`winlibs`、`go`、`rust` など）では、最新版が選ばれ、入っていなければインストールされます（[04-cli.md](04-cli.md) の `use`）。shim のメッセージの 2 行目は、バージョンを省略した形（`anyver use <ツール>`）を示します。入れてあるバージョンをそのまま使う場合は、バージョンを付けて実行します。
- 利用者向けの文なので、ルートを「anyver のフォルダー」と書きます。

### 9.1 導入と、コマンドが動かない場合

| 症状 | 主な原因 | 対処 | 参照 |
|---|---|---|---|
| 導入した直後に、`anyver` や入れたツールが「見つからない」と表示される | 導入の前から開いていたターミナルや VS Code には、ユーザー PATH の変更が反映されません（確認済み [42][104][208]）。 | 新しいターミナルを開きます（Windows Terminal は新しいタブ）。VS Code は、すべて閉じて起動し直します。インストール用スクリプトを実行した PowerShell では、そのまま使えます。 | [06](06-shell-integration.md) の 1 節 |
| 入れたツールを実行すると、`anyver: <ツール> のバージョンが設定されていません。`（英語では `anyver: no version is set for <ツール>.`）と表示される。または、別のフォルダーでは動かない（PC にある別のものが動く） | `anyver install` で入れただけで、使うバージョンを設定していません。または、`-l` を付けて、特定のフォルダーにだけ設定しました。 | `anyver use <ツール> <入れてあるバージョン>` を実行します（PC 全体に設定されます）。`anyver current` で、そのフォルダーで有効なバージョンを確かめられます。 | [04](04-cli.md) の `use`、[05](05-shim.md) の 7 節 |
| `python` と入力すると、Microsoft Store が開く | Python のバージョンを設定していない場所では、Windows に最初からある、Store へ誘導するためのコマンドが動きます（確認済み [206]）。 | `anyver use python` を実行します。 | [12](12-ecosystem.md) の 3.3 節 |
| npm を更新したのに、`npm --version` が変わらない | (a) `npm update -g` を使いました（npm 自体は、対象になりません）。(b) 別のバージョンの Node.js が有効なフォルダーで確認しています（npm は、Node.js のバージョンごとです）。(c) 見分けられない形で実行し、新しい npm が共有フォルダーに入りました。 | `npm install -g npm@latest` を、そのまま実行します。(c) は、`anyver doctor`（D-24）が知らせます。`npm uninstall -g npm` で取り除いてから、やり直します。 | [08](08-tools.md) の `node` |
| `corepack enable` を実行した後、しばらくすると `yarn` や `pnpm` が見つからなくなった | `corepack enable` が anyver の shims フォルダーに書いたファイルを、anyver が取り除きました（`anyver doctor` の D-25）。 | `npm install -g corepack` を実行します。`yarn` と `pnpm` のコマンドは、それだけで使えます。`corepack enable` は、要りません。pnpm は、`anyver use pnpm` でも入ります。 | [08](08-tools.md) の `node` |
| `corepack` が見つからない（プロジェクトの説明や、yarn のエラーに、`corepack enable` を実行するよう書かれている） | Node.js 25 以降には、corepack が同梱されていません（確認済み [88][309]）。 | `npm install -g corepack` を実行します。`corepack enable` は、要りません。 | [08](08-tools.md) の `node` |
| `yarn` を実行すると、`packageManager` と Corepack についてのエラーが表示される | 入っているのが yarn 1.x で、プロジェクトが、別の版の yarn を指定しています（実機で確認: 1.22.22）。 | `npm uninstall -g yarn` の後に、`npm install -g corepack` を実行します。 | [08](08-tools.md) の `node` |
| `npm install -g pnpm` で、インストール用のスクリプトが止められた、という警告が表示される。その後、`pnpm` を実行するたびに、Node.js を経由している、という知らせが表示される | npm 12 以降は、インストール用のスクリプトを、既定では実行しません（確認済み [303]）。 | `npm uninstall -g pnpm` の後に、`anyver use pnpm` を実行します。 | [08](08-tools.md) の `pnpm` |
| `pnpm add -g` が、コマンドの置き場が PATH にない、というエラー（`ERR_PNPM_GLOBAL_BIN_DIR_NOT_IN_PATH`）になる | pnpm は、グローバルに入れたコマンドの置き場が、PATH にあることを確かめます。shim は、PATH を変えません。エラーは `pnpm setup` を案内しますが、anyver では使いません。 | `anyver exec -- pnpm add -g <パッケージ>` を実行します。 | [08](08-tools.md) の `pnpm` |
| `pnpm install` が、`node_modules` を作り直す、と表示する。または、`pnpm add` が、ストアの場所が違う、というエラー（`ERR_PNPM_UNEXPECTED_STORE`）になる | 同じプロジェクトで、anyver の pnpm と、ほかの方法で入れた pnpm を使いました。ストアの場所が違います。 | `pnpm install` を実行します。その後は、どちらか一方だけを使います。 | [12](12-ecosystem.md) の 3.8 節 |
| pnpm を更新したのに、`pnpm --version` が変わらない。または、`anyver current` と違う版が表示される | (a) `pnpm self-update` や `npm install -g pnpm` で更新しました（使われるのは、ツール `pnpm` です）。(b) プロジェクトの `packageManager` に、別の版が書かれています（pnpm が、自分でその版に切り替えます）。 | (a) は、`anyver use pnpm <バージョン>` で更新します。`anyver doctor`（D-24）が、使われていない pnpm を知らせます。(b) は、意図した動きです。 | [08](08-tools.md) の `pnpm` |
| `pnpm` が、あるフォルダーでは動くのに、別のフォルダーでは「バージョンが設定されていません」と表示される。corepack で入れた pnpm が、使われなくなった | ツール `pnpm` を入れると、`pnpm` というコマンドは、ツール `pnpm` のものになります。`-l` を付けて、特定のフォルダーにだけ設定しました。 | `anyver use pnpm <入れてあるバージョン>` を実行します（PC 全体に設定されます）。 | [12](12-ecosystem.md) の 3.8 節 |
| `pnpm setup` を実行した後、`pnpm` が、anyver の設定と関係なく動く。anyver のフォルダーを削除した後も、PATH に pnpm の項目が残っている | `pnpm setup` が、ユーザー環境変数の `PNPM_HOME` と、ユーザー PATH の先頭の項目を、登録しました。 | ユーザー環境変数から、`PNPM_HOME` と、PATH の `%PNPM_HOME%\bin` を取り除きます。続けて、`anyver setup` を実行します。`anyver doctor`（D-20）が、`PNPM_HOME` があることを知らせます。 | [12](12-ecosystem.md) の 3.7 節 |
| 設定したものと違うバージョンが動く | (a) システム PATH に、他の方法で入れた同名のツールがあります。(b) そのフォルダーか親フォルダーの `.anyver` に、別のバージョンが書かれています。(c) Python の仮想環境が有効です。 | `anyver current` と `anyver which <コマンド>` で、有効なバージョンと設定元を確かめます。(a) は、`anyver doctor` が場所を表示します。ターミナルでは、`anyver setup --profile` で anyver を優先できます。VS Code の拡張機能など、プロファイルを読まないプログラムでの対処は、[12](12-ecosystem.md) の 4.2 節にあります。(b) と (c) は、意図した動きです。 | [06](06-shell-integration.md) の 2 節と 8 節、[12](12-ecosystem.md) の 4.2 節 |
| anyver を実行すると、「Windows によって PC が保護されました」と表示される | ブラウザーでダウンロードした、署名のない実行ファイルです（確認済み [202]）。 | 「詳細情報」から実行します。または、インストール用スクリプトで入れ直します。 | [06](06-shell-integration.md) の 1 節 |
| anyver や、入れたツールのコマンドが、実行できないようにブロックされる | 「スマート アプリ コントロール」が有効です。入手の方法に関係なく、評判のない署名なしの実行ファイルがブロックされます（確認済み [203]）。 | この機能が有効な PC では、署名を導入するまで、anyver を使えない可能性があります。 | [06](06-shell-integration.md) の 1 節 |
| インストールの途中で、「アクセスが拒否されました」と表示される | ウイルス対策ソフトが、展開した直後のファイルを検査しています。 | anyver は自動でやり直します。それでも失敗した場合は、同じコマンドをもう一度実行します。繰り返す場合は、anyver のフォルダーを、ウイルス対策ソフトの除外に登録します。 | 3.8 節 |
| PowerShell を開くたびに、「スクリプトの実行が無効になっているため、プロファイルを読み込めない」という趣旨のエラーが表示される | プロファイルのファイルがあり、実行ポリシーが、その実行を許可していません（確認済み [191]）。 | anyver は、この状態の PowerShell にはブロックを加えません。ブロックを加えた後に実行ポリシーが変わった場合は、`anyver doctor`（D-05）の案内に従います。他のソフトウェアが作ったプロファイルが原因のこともあります。 | 3.4 節、[06](06-shell-integration.md) の 4 節 |
| `anyver exec` で起動した PowerShell や、`anyver env` の出力を取り込んだ PowerShell で、`tsc` などが「スクリプトの実行が無効」という趣旨のエラーになる | 共有フォルダーが PATH に入り、PowerShell が、npm の作った `.ps1` を先に選んでいます。実行ポリシーが、その実行を許可していません。 | `tsc.cmd` のように、拡張子を付けて呼びます。または、`exec` と `env` を使わずに実行します。 | 3.4 節 |

### 9.2 ビルドに必要なものが足りない場合

| 症状 | 主な原因 | 対処 | 参照 |
|---|---|---|---|
| `pip install` が、C++ のビルドツール（Microsoft Visual C++）が必要だという趣旨のエラーで失敗する | そのパッケージに、使っている Python の系列に合う、ビルド済みの配布物（wheel）がありません。pip が、ソースからビルドしようとしています。 | 1 つ前の系列の Python を使います（バージョンを省略した `anyver use python` は、ビルド済みの配布物がそろった系列を選びます）。それでも必要な場合は、Visual Studio Build Tools を入れます。 | 4.5 節 |
| `npm install` が、`node-gyp` のエラー（Visual Studio や Python が見つからない）で失敗する | ネイティブ拡張のビルドに、Python と、Visual Studio Build Tools が必要です（確認済み [161]）。そのパッケージに、使っている Node.js に合う、ビルド済みのファイルがありません。 | LTS の系列の Node.js を使います（バージョンを省略した `anyver use node`）。それでも必要な場合は、`anyver use python` を実行し、Visual Studio Build Tools を入れます。 | 4.4 節 |
| Rust のビルドが、`link.exe` が見つからないという趣旨のエラーで失敗する | msvc 向けのビルドは、Visual Studio Build Tools を必要とします。次のどちらかの場合に起こります。(a) `config.toml` で `host` を msvc にして、Rust を入れました。(b) gnu 版のまま、ビルドの対象に msvc を加えました。 | anyver の既定は gnu 版で、Visual Studio Build Tools は不要です。msvc を使い続ける場合は、Visual Studio Build Tools を入れます。(a) を gnu 版に戻す手順は、表の下にあります。(b) は、プロジェクトの `.cargo/config.toml` から、`target` の指定を消します。 | 4.1 節、6.1 節 |
| Rust のリンク、Go の cgo を使うビルド、または CMake の構成が失敗し、出力に `anyver: no version is set for winlibs.`（日本語では `anyver: winlibs のバージョンが設定されていません。`）が含まれている。`winlibs-llvm` だけを入れてある場合は、`winlibs-llvm` と表示される | MinGW のツールを入れてあり、その場所で、バージョンが設定されていません。 | `anyver use winlibs <入れてあるバージョン>` を実行します。最新版でよければ、バージョンを省略できます。入れてあるのが `winlibs-llvm` の場合は、`anyver use winlibs-llvm <入れてあるバージョン>` を実行します。`anyver doctor`（D-22）が検出します。 | 3.7 節、4.1 節、4.3 節、4.8 節 |
| Rust のビルドが、C のコンパイラー（`gcc`）が見つからないという趣旨のエラーで失敗する | C や C++ を含むクレートのビルドには、MinGW のツールが必要です。Rust に同梱の MinGW は、リンク専用です。 | `anyver use winlibs` を実行します。 | 4.1 節 |
| Go のビルドが、C のコンパイラー（`gcc`）が見つからないという趣旨のエラーで失敗する | cgo を使うパッケージには、C コンパイラーが必要です。 | `anyver use winlibs` を実行します。cgo が不要なら、`CGO_ENABLED=0` を指定します（6.6 節）。 | 4.3 節 |
| Rust のビルドが、libclang が見つからない、または読み込めないという趣旨のエラーで失敗する | C のヘッダーから Rust のコードを生成するクレート（bindgen）が、libclang を必要とします。`winlibs` には、含まれません。 | `anyver unuse winlibs` の後に `anyver use winlibs-llvm` を実行し、`anyver exec -- cargo build` でビルドします。 | 4.10 節、5 節 |
| `winlibs-llvm` を入れたのに、`gcc --version` が変わらない。または、`clang` を実行すると、`anyver: winlibs-llvm のバージョンが設定されていません。` と表示される | 前者は、`winlibs` と `winlibs-llvm` の両方にバージョンが設定されていて、`gcc` などに `winlibs` のものが使われています。後者は、`winlibs-llvm` を入れただけで、設定していません。 | 前者は、`anyver unuse winlibs` を実行します。`anyver doctor`（D-14）が知らせます。後者は、`anyver use winlibs-llvm <入れてあるバージョン>` を実行します。 | 4.10 節 |
| Go のビルドが、`go.mod requires go >= <バージョン>` と `GOTOOLCHAIN=local` を含むエラーで止まる | プロジェクトが、使っている Go より新しいバージョンを要求しています。anyver は、Go が自動で別のバージョンに切り替える機能を止めています。 | プロジェクトのフォルダーで、`anyver use -l go <バージョン>` を実行します。 | 4.3 節、[08](08-tools.md) の `go` |
| CMake の構成が、Visual Studio やコンパイラーが見つからないという趣旨のエラーで失敗する | Visual Studio のない Windows で、ジェネレーターを指定していません。 | `anyver use ninja` と `anyver use winlibs` を実行し、`-G Ninja` を付けます。`-G` を毎回付けない場合は、`CMAKE_GENERATOR` を設定します（6.4 節）。 | 4.8 節 |
| ビルドした実行ファイルを起動すると、DLL（`libstdc++-6.dll` など）が見つからないと表示される | MinGW のランタイムを、動的にリンクしています。shims フォルダーには、DLL がありません。 | `-static` を付けてリンクします。または、`anyver exec -- .\app.exe` で実行します。 | 3.6 節 |
| Flutter のビルドが、シンボリックリンクを作れないという趣旨のエラーで失敗する | プラグインを含むプロジェクトのビルドに、開発者モードが必要です。 | Windows の設定で、開発者モードを有効にします。 | 3.3 節 |

**Rust を gnu 版に戻す手順**（`host` を msvc にして入れた場合）

1. `config.toml` の `[tools.rust.options]` から、`host` の行を消します。
2. `anyver uninstall rust <バージョン>` で、msvc 版として入れたバージョンを削除します。
3. `anyver install rust <バージョン>` で、同じバージョンを入れ直します。設定ファイルは変わらないので、そのまま使えます。

`host` の行を消しただけでは、変わりません。インストール済みのバージョンは、入れたときの `host` を使い続けるためです（[08-tools.md](08-tools.md) の `rust`）。

### 9.3 そのほか

| 症状 | 主な原因 | 対処 | 参照 |
|---|---|---|---|
| ターミナルで、`ninja` や `gcc` の日本語が文字化けする | UTF-8 の出力が、コードページ 932 のコンソールに書かれています。anyver の shim を通した場合は、自動で切り替わります。 | `anyver which ninja` で、anyver のものが使われているかを確かめます。次の場合は、shim を通らないので、`chcp 65001` を実行します。`anyver env` で取り込んだシェルから直接起動した場合と、`anyver exec -- code .` で起動した VS Code のターミナルから起動した場合です。切り替えを無効にした場合も、同じです。 | 3.5 節 |
| PowerShell で、ツールの出力を変数やパイプに取り込むと、日本語が文字化けする | PowerShell が、取り込んだ出力を、コードページ 932 として読んでいます。 | プロファイルに `[Console]::OutputEncoding = [System.Text.Encoding]::UTF8` を書きます。 | 3.5 節 |
| ビルドを途中で強制終了した後、コンソールの表示が変わった | 出力コードページを切り替えていた shim が、戻す前に終了しました。コンソールが 65001 のままです。 | `chcp 932` を実行するか、ターミナルを開き直します。 | 3.5 節、[05](05-shim.md) の 12 節 |
| 日本語版の Visual C++ と Ninja でビルドすると、インクルードしたファイルを知らせる行が大量に表示される。または、ヘッダーを変更しても再ビルドされない | コードページの切り替えで、コンパイラーの出力の目印が一致しなくなっています（推定。要検証 V-48）。 | `config.toml` で `ninja` の `console_utf8` を空にするか、`VSLANG=1033` を指定して、構成からやり直します。 | 4.8 節、6.4 節 |
| Java や Python の日本語の出力が、受け取る側のプログラムで文字化けする | anyver は、パイプへの出力を UTF-8 にしています。受け取る側が、コードページ 932 を前提にしています。 | 受け取る側を UTF-8 にします。または、anyver の既定の指定を元に戻します。Python は、`config.toml` の設定で戻します（6.2 節）。Java は、マニフェストの上書きで戻します（6.3 節）。 | 3.5 節、6.2 節、6.3 節 |
| 日本語が文字化けする（上のどれでもない） | ファイルの読み書きなどが、システムの文字コード（932）で行われています。 | ツールごとの設定を行います。Python、Java、.NET は `config.toml` に、Gradle はプロジェクトの `gradle.properties` に書きます（3.5 節の「anyver が設定しないもの」の表）。 | 3.5 節、6 節 |
| パスが長すぎるという趣旨のエラーが表示される | Windows のパスの長さの制限（260 文字）です。 | anyver のフォルダーとプロジェクトを、短いパスに置きます。`anyver doctor`（D-23）が、設定の状態を表示します。 | 3.2 節 |
| ツールが「新しいバージョンがあります」と表示して、更新のコマンドを案内する | — | npm と pip の案内は、そのまま実行してかまいません。Flutter の `flutter upgrade` は実行せず、`anyver use flutter <バージョン>` を使います。 | [12](12-ecosystem.md) の 3.7 節 |
| anyver のフォルダーを削除した後も、ドライブの直下に `.pnpm-store` が残っている。または、ユーザーフォルダーに yarn のキャッシュが残っている | pnpm は、anyver のフォルダーと別のドライブにあるプロジェクトのストアを、そのドライブの直下に作ります。yarn 1.x のキャッシュは、yarn の既定の場所に作られます。どちらも、anyver は場所を変えていません。プロジェクトが 10 以前の pnpm を指定している場合は、pnpm のキャッシュと状態（Windows は、`%LOCALAPPDATA%` の `pnpm-cache` と `pnpm-state`）も、残ります。 | 削除してかまいません。プロジェクトの `node_modules` は、そのまま使えます。 | [08](08-tools.md) の 7 節 |
| `flutter upgrade` や `rustup toolchain install` など、ツール自身のコマンドでバージョンを変えたら、表示と動作が合わなくなった | ツール自身の、更新や追加のコマンドは、anyver のフォルダーの中身を、anyver の記録と食い違う状態にします。 | `anyver uninstall <ツール> <バージョン>` でそのバージョンを削除し、`anyver use <ツール> <バージョン>` で入れ直します。Rust の場合と、状態が分からなくなった場合は、`anyver uninstall <ツール> --all` の後に入れ直します（`--all` は、パッケージで入れたコマンドとキャッシュも削除します）。 | [12](12-ecosystem.md) の 3.7 節 |
| パッケージを入れすぎて、ツールが動かなくなった。何が入っているか分からなくなった | — | `anyver uninstall <ツール> --all` で、そのツールを入れる前の状態に戻し、`anyver use <ツール>` で入れ直します。anyver ごと取り除く場合は、anyver のフォルダーの `uninstall.cmd` を使います。 | [04](04-cli.md) の `uninstall`、[06](06-shell-integration.md) の 6 節 |
