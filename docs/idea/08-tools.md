# 08. ツールのカタログ

同梱するツールごとに、入手元、展開の方法、実行ファイルの場所、設定する環境変数を示します。同梱のマニフェストを書くときの元情報です。同梱しないツールの扱いは、8 節にまとめます。

## 1. この資料の読み方

- 記載した URL、ファイル名、JSON の項目名は、2026-12-22〜24 の調査時点のものです（2026-12-23 に調べたのは `winlibs-llvm`、2026-12-24 に調べたのは `pnpm` と、`node` の節の yarn と corepack です）。**マニフェストを書くときは、必ず実際の配布元にアクセスして確認してください。** 配布元の形式は予告なく変わります。
- 確認の状況は、「確認済み」「実機で確認」「推定」「要検証」「仕様」の区分で示します。区分の定義は、[12-ecosystem.md](12-ecosystem.md) の 1 節にあります。
- `[n]` は、出典の番号です（[02-research.md](02-research.md) の 9 節の一覧）。
- 「要検証（V-xx）」は、実装のフェーズで確かめる事項です。番号は、[11-decisions.md](11-decisions.md) の 4 節の検証項目を指します。確かめるまでの扱いが要る事項には、既定の扱いを書いてあります。
- 置換（`{version}` など）と項目名は [07-manifest.md](07-manifest.md) に従います。バージョン一覧から得る置換（`pattern` の名前付きグループ、`{tag}`、`[versions.fields]` の名前、内蔵処理が返す値）を使えるのは、`[install]` の中だけです（[07-manifest.md](07-manifest.md) の 5.2 節）。`[bins]`、`[env]`、`[notes]` では使えません。
- 「フェーズ」は、[10-roadmap.md](10-roadmap.md) で対応する段階です。
- 各ツールの表は、マニフェストに書く主な内容を示します。「共有フォルダー」「環境変数」「`launch` のコマンド」「自動 reshim」「パスの制限」「おすすめのバージョン」の行がないツールには、その項目を書きません（`shared_dirs`、`[env]`、`[bins.launch]`、`auto_reshim`、`plain_path`、`default_version`）。`auto_reshim` と `plain_path` は既定の `false`、`default_version` は既定の `latest` になります。
- 「案内」の行があるツールだけが、インストール後の案内（`[notes]`）を持ちます。案内する内容の一覧は、[13-tool-setup.md](13-tool-setup.md) の 7.1 節にあります。文面は、この資料と、[07-manifest.md](07-manifest.md) の Rust の例に示します。ツールを実装するフェーズで、実機の結果に合わせて直します。
- ツールの節は、節番号ではなく、「`node` の節」のように、ツール名で参照します。

## 2. 一覧

| ツール名 | 対象 | フェーズ（Windows） | Windows x64 | Linux x64 | バージョン一覧 | インストール | 内蔵処理 |
|---|---|---|---|---|---|---|---|
| `go` | Go | 1 | ○ | ○ | `json` | `archive` | — |
| `node` | Node.js | 2a | ○ | ○ | `json` | `archive` | — |
| `python` | Python | 2a | ○ | ○ | `json`／`builtin` | `archive` | `pbs`（Linux） |
| `java` | JDK（Eclipse Temurin） | 3 | ○ | ○ | `builtin` | `archive` | `adoptium` |
| `dotnet` | .NET SDK | 3 | ○ | ○ | `builtin` | `archive` | `dotnet` |
| `rust` | Rust | 3 | ○ | ○ | `text` | `builtin` | `rustup` |
| `cmake` | CMake | 3 | ○ | ○ | `git-tags` | `archive` | — |
| `ninja` | Ninja | 3 | ○ | ○ | `git-tags` | `archive` | — |
| `winlibs` | WinLibs（GCC と MinGW-w64） | 3 | ○ | — | `git-tags` | `archive` | — |
| `winlibs-llvm` | WinLibs（LLVM を含む配布物） | 3 | ○ | — | `git-tags` | `archive` | — |
| `pnpm` | pnpm（12 以降） | 3 | ○ | ○ | `git-tags` | `archive` | — |
| `dart` | Dart SDK | 5 | ○ | ○ | `json` | `archive` | — |
| `flutter` | Flutter | 5（最後） | ○ | ○ | `json` | `archive` | — |
| `android-sdk` | Android SDK コマンドラインツール | 5（最後） | ○ | ○ | `builtin` | `archive` | `android-sdk` |

Linux での対応は、フェーズ 1〜3 のツールがフェーズ 4、`dart`、`flutter`、`android-sdk` がフェーズ 5 です（`winlibs` と `winlibs-llvm` は、Windows だけです）。同梱のマニフェストの Linux 向けの定義（`[platforms.linux-x64]`）は、そのフェーズで足します（[10-roadmap.md](10-roadmap.md) の 5 節）。`python` の Linux 版は、入手元が Windows と違い、内蔵処理 `pbs` を使います。

`flutter` と `android-sdk` は、他のツールと性質が大きく異なります（`flutter` の節と `android-sdk` の節）。フェーズ 5 の最後に対応し、問題が大きい場合は最初の正式版の対象から外してかまいません。

`winlibs` は、gnu の Rust と Go の cgo が必要とする C コンパイラーなので、`rust` と同じフェーズ 3 で対応します。`winlibs-llvm` は、`winlibs` の内容に LLVM（`clang`、libclang など）を加えた配布物で、同じフェーズ 3 で対応します（DEC-44、DEC-62）。

`pnpm` は、Node.js のパッケージ管理ツールです。12 から、Node.js なしで動くネイティブの実行ファイルになりました。フェーズ 3 で実装する項目（`git-tags`、`min_version`、`source = "github"`）だけで書けるので、フェーズ 3 で対応します（DEC-71）。

同梱するのは、言語の処理系と SDK、それらでのビルドに必要なコンパイラーとビルド用のツール（`cmake`、`ninja`、`winlibs`、`winlibs-llvm`）、および `pnpm` の 14 個です（DEC-59、DEC-62、DEC-71）。タスクランナーのような単体のコマンドは、同梱しません。パッケージ管理ツールのうち、同梱するのは `pnpm` だけです。npm は、Node.js に同梱のものを使います。yarn は、npm で入れます（`node` の節）。対象から外したツール、単体のコマンドの入れ方、追加の候補は、8 節にまとめます。

### 共通の注意

- **GitHub の API の回数制限**: 認証なしでは 1 時間に 60 回です。バージョン一覧の取得には API を使わず、`git-tags` を使います。API を使うのは、チェックサムを得るための 1 回（`source = "github"`）だけです。環境変数 `ANYVER_GITHUB_TOKEN`、なければ `GITHUB_TOKEN` があれば、認証に使います。
- **ツールが後から入れるコマンド**: `npm install -g`、`pip install`、`go install`、`cargo install` などで入るコマンドの置き場と、バージョンを切り替えたときの動きは、[12-ecosystem.md](12-ecosystem.md) の 3 節にまとめます。
- **親から受け取る環境変数**: 別のインストール先を指す変数（`GOROOT`、`PYTHONHOME`、`JAVA_HOME` など）が親プロセスにあると、ツールが正しく動かないことがあります。各ツールの「取り除くもの」に挙げた変数を、マニフェストの `[env]` で空にします（[07-manifest.md](07-manifest.md) の 4.7 節）。新しいツールを加えるときは、そのツールが参照する変数を調べてください。
- **最新のタグに配布物がまだない**: タグが作られてから配布物がそろうまで、時間が空くことがあります。ダウンロードが 404 になった場合は、エラーに添えて、「この OS 向けの配布物がまだ公開されていない可能性があります。別のバージョンを指定してください」と案内します。
- **ツール同士の依存**: `android-sdk` は `java` を必要とします。マニフェストの `requires` に書きます。
- **前提のソフトウェアと個別の設定**: 展開しただけでは足りないもの（Visual Studio Build Tools、Git、OS のパッケージ、設定ファイルなど）と、anyver の扱いは、[13-tool-setup.md](13-tool-setup.md) にツールごとにまとめます。PC 側の準備が必要なツールは、マニフェストの `[notes]` で、インストール後に案内を表示します。
- **MinGW のツール（`winlibs`、`winlibs-llvm`）**: PC 全体に設定しておくことを勧めます。理由と、設定していない場所で起こることは、`winlibs` の節に書きます。
- **おすすめのバージョン**: バージョンを省略したときに入る系列を、マニフェストの `default_version` で定めます（[07-manifest.md](07-manifest.md) の 4.1 節。確定の規則は、[04-cli.md](04-cli.md) の「ツール名とバージョンの指定」）。指定するのは、`node`、`python`、`java`、`dotnet` です。ほかのツールは指定せず、最新のバージョンが入ります。値は、anyver を公開するたびに見直します。
- **空白や非 ASCII 文字を含むパス**: 配布元が制限を明記しているツール（`winlibs`、`winlibs-llvm`、`flutter`、`android-sdk`）は、マニフェストで `plain_path = true` を指定します。根拠は、[13-tool-setup.md](13-tool-setup.md) の 3.1 節にあります。
- **日本語の Windows での文字化け**: コンソールのコードページの既定は 932 です。shim は、マニフェストが `console_utf8` で指定したコマンドの実行中だけ、コンソールの出力コードページを 65001 にします。同梱のマニフェストで指定するのは、`ninja`、`winlibs` と `winlibs-llvm` の GCC のコマンド、JDK 19 以降の `java` のコマンドです。`anyver exec` は、起動するコマンドが一致するかどうかを調べず、対象のツールに `console_utf8` の指定が 1 つでもあれば、実行中だけ切り替えます（[04-cli.md](04-cli.md) の `exec`）。パイプへの出力は、`python` と `java`（JDK 19 以降）を、既定で UTF-8 にそろえます。全体は、[13-tool-setup.md](13-tool-setup.md) の 3.5 節にまとめます（DEC-60、DEC-61）。
- **ツール自身のバージョン切り替え機能**: Go（`GOTOOLCHAIN`）、Rust（`rust-toolchain.toml`）、.NET（`global.json`）、Flutter（`flutter upgrade`）、pnpm（`package.json` の `packageManager`）は、自分でバージョンを切り替える機能を持ちます。各ツールの節に、anyver での扱いを書きます。anyver が扱わない Gradle にも、ラッパーという同じ種類の機能があります（[13-tool-setup.md](13-tool-setup.md) の 4.11 節）。

## 3. フェーズ 1 のツール

### `go`

| 項目 | 内容 |
|---|---|
| バージョン一覧 | `https://go.dev/dl/?mode=json&include=all`。配列の各要素に `version`（`go1.27.5` の形）と `files[]`（`filename`、`os`、`arch`、`sha256`、`kind`）があります。 |
| URL | `https://go.dev/dl/go{version}.{os}-{arch}.{ext}`（`windows-amd64.zip`、`linux-amd64.tar.gz`）。 |
| 検証 | 一覧の JSON に含まれる `sha256`。 |
| 展開 | 先頭フォルダー `go/` を取り除きます。 |
| 実行ファイル | `bin` |
| 共有フォルダー | `{data_dir}/gopath/bin`（`go install` で入れたコマンド。全バージョンで共有） |
| 環境変数 | `GOPATH={data_dir}/gopath`、`GOCACHE={cache_dir}/build`、`GOENV={data_dir}/env`、`GOTOOLCHAIN=local`。取り除くもの: `GOROOT`、`GOBIN`、`GOMODCACHE` |
| 自動 reshim | 有効 |

- **`GOTOOLCHAIN=local` を既定にします。** Go は、`go.mod` が新しいバージョンを要求すると、別のバージョンを自動でダウンロードして切り替える機能を持ちます。anyver が選んだバージョンと実際に動くバージョンが食い違わないよう、この機能を止めます。自動の切り替えを使いたい利用者は、`config.toml` の `[tools.go.env]` に `GOTOOLCHAIN = "auto"` と書いて、戻せます。
- `go.mod` の `go` 行が、使っている Go より新しい場合は、Go がエラーを表示します。エラーは、`go: go.mod requires go >= <バージョン> (running go <バージョン>; GOTOOLCHAIN=local)` という形です（Go のソースで確認）。プロジェクトのフォルダーで、`anyver use -l go <バージョン>` を実行して合わせます。
- **Go には、自分自身を更新するコマンドがありません。** 別のバージョンを入れる公式の方法（`go install golang.org/dl/go<バージョン>@latest` と `go<バージョン> download`）は、`%USERPROFILE%\sdk` に入れ、場所を変えられません。anyver では使わず、`anyver use go <バージョン>` を使います。
- **`GOROOT`、`GOBIN`、`GOMODCACHE` を取り除きます。** これらが親プロセスから渡されると、Go は自分のフォルダーや `GOPATH` ではなく、渡された場所を使います。前身ツールや他の方法で入れた Go が設定している場合と、VS Code の Go の拡張機能が、取得した値を自分の環境に保持して渡してくる場合があります。取り除けば、Go は自分の場所と `GOPATH` から判断します。
- `go install` で入れたコマンドは、`GOBIN` がなければ `GOPATH/bin` に入ります。別の OS 向けにビルドしたものは、その下のフォルダーに入るので、shim にはなりません。
- `go install` で入れたコマンドは単体の実行ファイルなので、Go のバージョンを切り替えても動きます。ただし、shim が起動するには、その場所で `go` のバージョンが設定されている必要があります。
- `GOENV` をルート内に向けているので、他の方法で入れた Go で `go env -w` した設定（`GOPRIVATE` など）は引き継がれません。anyver の Go で設定し直します。全バージョンで共有されます。
- モジュールキャッシュ（`gopath/pkg/mod`）は読み取り専用で作られます。削除するときは属性を外す必要があります。
- 依存パッケージの C のソースは、モジュールキャッシュの中をカレントフォルダーとしてコンパイルされます。`gcc` を anyver で管理している場合のバージョンは、「設定の引き継ぎ」（[03-architecture.md](03-architecture.md) の 3 節）によって、`go` を実行した場所のものになります。
- **cgo には C コンパイラーが必要です。** Windows では、MinGW のツール（`winlibs` または `winlibs-llvm`）を使います。Go は、`gcc` が PATH にあるかどうかで cgo の既定を決めます。MinGW のツールを入れると、`gcc` の shim が常に PATH にあるので、cgo の既定が有効になります。そのバージョンを設定していない場所で、cgo を使うパッケージをビルドすると、失敗します。MinGW のツールを PC 全体に設定しておくか（`winlibs` の節）、cgo が不要なら `CGO_ENABLED=0` を指定します（[13-tool-setup.md](13-tool-setup.md) の 3.7 節と 4.3 節）。
- Go 1.25 以降の cgo は、Windows で Binutils 2.37 以降の GCC を必要とします。`-race` は、MinGW-w64 のランタイム v8 以上を必要とします。

マニフェストの全文は、[07-manifest.md](07-manifest.md) の Go の例にあります。

## 4. フェーズ 2a のツール

### `node`

| 項目 | 内容 |
|---|---|
| バージョン一覧 | `https://nodejs.org/dist/index.json`。各要素に `version`（`v22.11.0` の形）、`files[]`（`win-x64-zip`、`linux-x64` などの文字列）、`lts` があります。先頭に開発版が含まれるので、正規表現で除きます。 |
| URL | `https://nodejs.org/dist/v{version}/node-v{version}-{os}-{arch}.{ext}`（`win-x64.zip`、`linux-x64.tar.gz`）。 |
| 検証 | `https://nodejs.org/dist/v{version}/SHASUMS256.txt`（`sums` 形式）。 |
| 展開 | 先頭フォルダーを 1 つ取り除きます。 |
| 実行ファイル | Windows は `.`（`node.exe` など）。Linux は `bin`。 |
| 共有フォルダー | Windows は `{data_dir}/npm`、Linux は `{data_dir}/npm/bin`（`npm install -g` で入れたコマンド。全バージョンで共有） |
| `launch` のコマンド | `npm` と `npx`。`node` に `npm-cli.js`（`npx-cli.js`）を渡して起動します。`npm` には、`--require` で `anyver-npm-guard.cjs` を読み込ませます。 |
| 展開後の手順 | インストール先に `anyver-npm-guard.cjs` を書きます（`[[install.post]]` の `write`）。配布物に同梱の、npm と npx の起動用のファイルを削除します（`delete`。対象のファイルは、「同梱の起動用のファイルの削除」に示します）。 |
| 環境変数 | `npm_config_prefix={data_dir}/npm`、`npm_config_cache={cache_dir}`、`COREPACK_HOME={cache_dir}/corepack`、`YARN_GLOBAL_FOLDER={data_dir}/yarn` |
| 自動 reshim | 有効 |
| おすすめのバージョン | LTS の系列のうち、最も新しいもの（調査時は `26`。値を決めるときは、一覧の `lts` で確かめます）。LTS でない系列は、サポートの期間が短いので、既定にしません。 |

#### グローバルパッケージの置き場

- **グローバルパッケージは、全バージョンで共有します。** `npm install -g` の行き先（npm のグローバルの置き場。prefix）を、`{data_dir}/npm` の 1 か所にします。入れたコマンド（AI エージェントの CLI など）は、共有フォルダーに置かれ、プロジェクトがどの Node.js のバージョンを指定していても使えます。実行には、その場所で有効な Node.js が使われます。
- zip や tar で配布される Node.js では、設定がなければ、`npm install -g` の行き先は Node.js 自身のフォルダーです。環境変数 `npm_config_prefix` を明示することで、行き先を `{data_dir}/npm` にします。環境変数は `~/.npmrc` の設定より優先されるので、利用者の `~/.npmrc` に別の行き先が書かれていても、ルート内に収まります。
- グローバルの置き場の中の配置は、OS によって違います。Windows では、置き場の直下に `<名前>.cmd`、`<名前>.ps1`、`<名前>`（拡張子なし）の 3 つが作られます。Linux では、`bin` の下にシンボリックリンクが作られます。Windows では `.cmd` だけを shim の対象にします。
- `npm install -g` で入れたコマンドは、npm が作る `.cmd` を cmd 経由で起動します（[05-shim.md](05-shim.md) の 6.2 節）。`.cmd` は、隣に `node.exe` がなければ PATH の `node` を呼ぶので、`node` の shim をもう一度通ります。
- ネイティブ拡張を含むグローバルパッケージは、Node.js のメジャーバージョンを変えると動かなくなることがあります。`npm rebuild -g` を実行するか、入れ直します。
- 脆弱性の確認と更新は、`npm outdated -g` と `npm update -g` で、全体に対して 1 回で行えます。`npm audit` はグローバルパッケージを検査できないので、管理が必要なツールはプロジェクトの `devDependencies` に入れることを、説明書で勧めます。

#### `npm` と `npx` の起動

**`npm` と `npx` は、同梱の `npm.cmd` を介さずに起動します。** Windows で cmd を挟まないので、引数の受け渡しが確実になり、Ctrl+C で止めたときに cmd の確認が出ません。起動するのは、常に、その Node.js のインストール先にある npm です。

#### npm 自体の更新

**npm 自体は、npm 自身のコマンドで、そのまま更新できます**（DEC-46、DEC-57）。更新したい Node.js が有効なフォルダーで、npm や解説記事が案内するとおりに実行します。

```text
> npm install -g npm@latest
anyver: Node.js 22.11.0 に同梱の npm を更新します（ほかのバージョンの Node.js には影響しません）。
```

- anyver は、`npm` を起動するときに、小さなスクリプト（`anyver-npm-guard.cjs`）を Node.js に読み込ませます。スクリプトは、npm が動き出す前に引数を調べます。引数が「グローバルへの、npm という名前のパッケージのインストール」であれば、**その 1 回だけ**、行き先を、有効な Node.js のインストール先に変えます。それ以外のコマンドには、何もしません。
- 新しい npm は、同梱の npm と同じ場所（Windows は `<インストール先>\node_modules\npm`、Linux は `<インストール先>/lib/node_modules/npm`）に入り、置き換わります。影響するのは、その Node.js のバージョンだけです。npm の各バージョンは、動かせる Node.js の範囲が決まっているので、全バージョンで共有することはしません。
- npm は、npm 自身をグローバルに入れるとき、その Node.js が対応していないバージョンであれば、エラーにします（npm のソースで確認）。たとえば npm 12 は、Node.js 22.22.2 以降、24.15.0 以降、26 以降を必要とします。バージョンごとに更新する方式なので、この検査がそのまま働きます。
- **npm の更新通知が案内するコマンドは、そのまま働きます。** 通知は `To update run: npm install -g npm@<バージョン>` と案内します。anyver は、通知を止めません。
- **`npm update -g` は、npm 自体を更新しません。** 対象は、グローバルの置き場にあるパッケージだけです。`npm update -g npm` も、何も変えません。npm 自体の更新には、`npm install -g npm@latest` を使います。スクリプトが `update` を対象にしないのは、npm の `update` の経路に、対応していない Node.js への導入を止める検査がないためです（npm のソースで確認）。
- ほかのパッケージ（`npm install -g typescript` など）は、グローバルの置き場（`{data_dir}/npm`）に入ります。npm と、ほかのパッケージを 1 つのコマンドで同時に指定した場合は、全部が、その Node.js のインストール先に入ります（そのバージョンだけで使えます）。分けて実行することを勧めます。
- 利用者が `--prefix` を明示した場合は、スクリプトは何もしません。
- 一時的に別のバージョンの npm を使うだけなら、`npx npm@<バージョン> <コマンド>` でも実行できます。

#### 同梱の起動用のファイルの削除

**Windows の配布物に同梱の、npm と npx の起動用のファイルは、インストール時に削除します**（`npm`、`npm.cmd`、`npm.ps1`、`npx`、`npx.cmd`、`npx.ps1`）。anyver の `npm` と `npx` は、`launch` で `npm-cli.js` を直接起動するので、削除しても動作は変わりません。削除する理由は 2 つあります。

1. **残すと、npm 自体の更新が失敗します。** npm は、グローバルの置き場に、入れようとするパッケージと同名の起動用のファイルが既にある場合、それが npm 自身の作る形式でなければ、「ファイルが既にある」というエラー（`EEXIST`）にします。同梱のファイルは、この形式ではありません（npm 12.2.3 のソースで確認。実行は試していません）。`--force` を付ければ通りますが、対応していない Node.js への導入を止める検査も外れるので、使いません。
2. **同梱の `npm.cmd` は、別の npm を起動することがあります。** 同梱の `npm.cmd` は、グローバルの置き場に npm があれば、同梱の npm ではなく、そちらを起動します。anyver はグローバルの置き場を全バージョンで共有しているので、残すと、`anyver exec` の中で、どの Node.js も同じ npm を使うことになります。

- npm 自体を更新すると、npm が、自分の形式で起動用のファイルを作り直します。この形式のファイルは、常にその Node.js のインストール先の npm を起動します。次回からの更新も、そのまま通ります。
- Linux の配布物には、インストール先の直下にこれらのファイルがないので、何も削除されません。`bin/npm` は、パッケージの中を指すシンボリックリンクで、npm の検査を通る見込みです（推定）。
- 削除した状態で、npm 自体の更新が実際に通ることは、要検証（V-30）です。

#### 起動時に読み込むスクリプト

スクリプト（`anyver-npm-guard.cjs`）の内容は、次のとおりです。同梱のマニフェストの `[[install.post]]` の `write` に、このまま書きます。判定の規則を変える場合は、[10-roadmap.md](10-roadmap.md) の 3 節の手順で決定を記録してください。

```js
// anyver-npm-guard.cjs
// Loaded by anyver with "node --require" before npm starts.
// Makes "npm install -g npm" update the npm bundled with THIS Node.js
// instead of putting a second, unused copy into the shared global folder.
'use strict'
try {
  const args = process.argv.slice(2)
  const INSTALL = ['install', 'i', 'in', 'ins', 'inst', 'insta', 'instal', 'isnt', 'isnta',
    'isntal', 'isntall', 'add']
  let isGlobal = false
  let hasPrefix = false
  const words = []
  for (let i = 0; i < args.length; i++) {
    const a = args[i]
    if (a === '-g' || a === '--global' || a === '--global=true' || a === '--location=global') {
      isGlobal = true
    } else if (a === '--location' || a === '-L') {
      if (args[i + 1] === 'global') isGlobal = true
      i++
    } else if (a === '--prefix' || a.startsWith('--prefix=')) {
      hasPrefix = true
    } else if (!a.startsWith('-')) {
      words.push(a)
    }
  }
  const isNpm = (w) => /^npm(@|$)/.test(w)
  if (isGlobal && !hasPrefix && INSTALL.includes(words[0]) && words.slice(1).some(isNpm)) {
    process.env.npm_config_prefix = __dirname
    const ja = process.env.ANYVER_LANG
      ? process.env.ANYVER_LANG === 'ja'
      : process.stderr.isTTY && /^ja\b/i.test(Intl.DateTimeFormat().resolvedOptions().locale)
    const v = process.versions.node
    console.error(ja
      ? `anyver: Node.js ${v} に同梱の npm を更新します（ほかのバージョンの Node.js には影響しません）。`
      : `anyver: updating the npm bundled with Node.js ${v} (other Node.js versions are not affected).`)
  }
} catch (e) {
  // Never block npm because of this file.
}
```

判定の規則は、次のとおりです。

| 項目 | 規則 |
|---|---|
| 対象のコマンド | 最初の、`-` で始まらない引数が、`install`、または npm が定めるその別名（`i`、`add` など。npm 12.2.3 の一覧で確認）である。`update` は対象にしない。 |
| グローバルの指定 | 引数に、`-g`、`--global`、`--global=true`、`--location=global`、`--location global`、`-L global` のいずれかがある。 |
| 対象のパッケージ | コマンド名より後ろの、`-` で始まらない引数に、`npm`、または `npm@` で始まるものがある（`npm-check-updates` などは対象外）。npm 自身が、npm の更新かどうかを判定するときの式と同じである。 |
| 除外 | 引数に `--prefix` がある場合は、何もしない。 |
| 行うこと | 環境変数 `npm_config_prefix` に、このスクリプトのあるフォルダー（Node.js のインストール先）を設定する。標準エラー出力に、1 行の知らせを表示する（言語の選び方は、shim と同じ）。 |
| 守ること | 例外を外へ出さない。npm の引数と終了コードを変えない。ファイルを書かない。条件に合わない場合は、環境変数も出力も変えない。 |

- `--require` で読み込むので、Node.js が最初に実行するファイルは `npm-cli.js` のままです。npm が子プロセスへ渡す自分の場所（環境変数 `npm_execpath`）も変わりません。引数の判定と、行き先の変更までは、実機で確認しました（npm 12.2.3 と Node.js 22.23.1）。実際の更新は、要検証（V-30、V-43）です。
- `--require` は、起動時の引数であり、環境変数ではありません。npm が起動する別のコマンド（プロジェクトのスクリプト、入れたパッケージのコマンド）には、引き継がれません。Node.js の `fork` で起動されたプロセスには引き継がれますが、スクリプトは、条件に合わない引数に対しては何もしません。npm の通常の動作が変わらないことは、要検証（V-43）です。

**スクリプトが見分けるのは、よく使われる形だけです。** 次の場合は見分けられず、新しい npm は、グローバルの置き場（`{data_dir}/npm`）に入ります。共有フォルダーに `npm` という名前のコマンドができますが、shim 経由では、使われません（[05-shim.md](05-shim.md) の 10 節。`anyver exec` と `anyver env` の下では、共有フォルダーのものが先に見つかります。[04-cli.md](04-cli.md) の `exec`）。`anyver doctor` の D-24 が知らせるので、`npm uninstall -g npm` で取り除き、通常の形でやり直します。

| 見分けられない場合 | 例 |
|---|---|
| コマンド名より前に、値を取るオプションがある | `npm --registry <URL> install -g npm` |
| 1 文字のオプションを、まとめて書いている | `npm install -gf npm` |
| グローバルの指定を、環境変数や `.npmrc` で行っている | `npm_config_global=true` |
| パッケージを、名前以外の形で指定している | 配布物の URL、Git のリポジトリ |
| shim を通らずに npm を起動している | `node <npm-cli.js のパス> ...`。`anyver exec -- npm ...`（Linux では常に。Windows では、npm 自体を一度更新した後）。`exec` の下では、本物のフォルダーにある `npm`（Windows では、npm が作り直した `npm.cmd`）が、shim より先に見つかります（Linux は推定。要検証（V-43））。 |

#### yarn、corepack、pnpm

yarn は、anyver のツールではありません。npm で入れます。pnpm は、別のツール `pnpm` として同梱します（`pnpm` の節。DEC-71）。

| 使いたいもの | 入れ方 | 入る場所 |
|---|---|---|
| yarn（プロジェクトが `packageManager` で版を指定している場合。yarn 2 以降は、通常これに当たります） | `npm install -g corepack` | 共有フォルダー（`corepack`、`yarn`、`yarnpkg`、`pnpm`、`pnpx` の 5 つのコマンド） |
| yarn 1.x だけ | `npm install -g yarn` | 共有フォルダー（`yarn`、`yarnpkg`） |
| pnpm | `anyver use pnpm`（`pnpm` の節） | `pnpm` のインストール先 |

corepack:

- **corepack は、Node.js 24 までに同梱されています。25 以降には、同梱されていません**（確認済み [88][309]）。同梱されていない Node.js でも、`npm install -g corepack` で入れられます（確認済み [223]）。調査時の最新の corepack（0.37.0）が対応する Node.js は、22.22.2 以降、24.15.0 以降、26 以降です（確認済み [298]）。
- **`npm install -g corepack` だけで、`yarn` と `pnpm` のコマンドも使えるようになります。`corepack enable` は要りません。** corepack のパッケージは、`corepack` のほかに、`yarn`、`yarnpkg`、`pnpm`、`pnpx` のコマンドを持っています（確認済み [298]）。npm がこれらを共有フォルダーに置き、anyver が shim を作ります。anyver の下で動くことは、要検証（V-44）です。
- **同じ名前のコマンドが、ツール本体のコマンドにある場合は、そちらが使われます**（[05-shim.md](05-shim.md) の 10 節）。ツール `pnpm` を入れてあれば、corepack が置いた `pnpm` と `pnpx` は、使われません。Node.js 24 以前が有効なフォルダーでは、`corepack` は、Node.js に同梱のものが使われ、`yarn` は、npm で入れた corepack のものが使われます。`anyver doctor` の D-24 が、同じ名前のコマンドがあることを知らせますが、取り除く必要はありません（要検証（V-44））。
- **共有フォルダーの corepack は、1 つです。** どの Node.js のバージョンが有効なフォルダーでも、同じ corepack が使われます。最新の corepack が対応していない Node.js も使う場合は、その Node.js で動く版を、版を指定して入れます（`npm install -g corepack@<バージョン>`）。または、yarn 1.x（`npm install -g yarn`）を使います。対応していない Node.js で動かした場合の動きは、要検証（V-44）です。
- corepack の `yarn` と `pnpm` は、プロジェクトの `package.json` の `packageManager` に書かれた版を、ダウンロードして実行します。指定がないプロジェクトでは、corepack の既定の版を使います。ダウンロードしたものは、`COREPACK_HOME` によって、ルート内に置かれます（既定の場所は、ユーザーフォルダーの下です。確認済み [223]）。
- 端末で、まだダウンロードしていない版を初めて使うときは、corepack が確認を求めます（`Do you want to continue? [Y/n]`）。標準入力が端末でない場合（AI エージェント、CI）と、環境変数 `CI` がある場合は、確認を求めずにダウンロードします（確認済み [308]）。
- **`corepack enable` は、要りません。実行すると、次の shim の更新までの間だけ効き、その後は取り除かれます。** `corepack enable` は、PATH で最初に見つかった `corepack` のあるフォルダーに、`yarn` や `pnpm` の起動用のファイル（`.cmd`、`.ps1`、拡張子なし）を書きます（確認済み [222]）。anyver では、それが shims フォルダーになる見込みです（推定。要検証（V-44））。shims フォルダーは、anyver だけが書き込む場所です。anyver は、次に shim を更新するときに、これらのファイルを取り除きます（[05-shim.md](05-shim.md) の 10 節）。`anyver doctor` の D-25 が知らせます。`npm install -g corepack` で入れてあれば、取り除かれた後も、共有フォルダーの `yarn` と `pnpm` が使われます。
- Node.js 24 以前に同梱の corepack だけを使い、`corepack enable` を実行した場合は、書かれたファイルが取り除かれると、`yarn` と `pnpm` が見つからなくなります。`npm install -g corepack` を実行します（[13-tool-setup.md](13-tool-setup.md) の 9 節）。

yarn:

- **yarn 1.x は、`packageManager` に yarn 1.x 以外が書かれたプロジェクトでは、エラーで止まります**（1.22.20 以降。実機で確認: 1.22.22。確認済み [305]）。エラーの文は `corepack enable` を案内しますが、anyver では、`npm install -g corepack` を実行します。
- **`npm install -g yarn` と `npm install -g corepack` は、両方は入れられません。** どちらも、共有フォルダーに `yarn` という名前の起動用のファイルを作ります。後から入れるほうが、「ファイルが既にある」というエラー（`EEXIST`）になる見込みです（推定 [219]）。先に入れたほうを `npm uninstall -g` で取り除いてから、入れます。corepack の `yarn` は、`packageManager` の指定がないプロジェクトでも使えるので、迷う場合は corepack を入れます。
- yarn 2 以降（4.19.0 で確認）は、`packageManager` に書かれた版と自分の版が違っても、そのまま動きます（実機で確認 [306]）。プロジェクトの版に合わせるのは、corepack の役割です。
- **yarn のデータの置き場は、`YARN_GLOBAL_FOLDER` で、ルート内（`{data_dir}/yarn`）に向けます**（DEC-72）。yarn 2 以降では、PC 全体で共有するキャッシュが、この下の `cache` に入ります。yarn 1.x では、`yarn global add` で入れたパッケージが、ここに入ります（どちらも実機で確認 [305][306]。同じフォルダーを両方が使っても支障がないことは、要検証（V-60））。キャッシュですが、`cache` ではなく、`data` の側に置きます。PnP を使うプロジェクトが、このキャッシュの中のファイルを、直接参照するためです。`anyver clean --tool-caches` では、消えません。`anyver uninstall node --all` と、ルートの削除では、消えます。消えた後は、プロジェクトで `yarn install` を実行します。
- **yarn 1.x のキャッシュは、ルートの外に残ります**（Windows は `%LOCALAPPDATA%\Yarn\Cache`、Linux は `~/.cache/yarn`。7 節）。場所を変えるには、環境変数 `YARN_CACHE_FOLDER` を使うしかありません。yarn 2 以降も同じ変数を読みます。キャッシュをプロジェクトの中（`.yarn/cache`）に置く設定のプロジェクトでは、キャッシュの行き先が、この変数の場所に変わります（実機で確認: 4.19.0）。`.pnp.cjs` は、キャッシュへの相対パスを持つので、リポジトリに入れてある `.pnp.cjs` も書き換わる見込みです（推定）。そのため、同梱のマニフェストでは設定しません（DEC-72）。yarn 1.x だけを使う利用者は、`config.toml` で設定できます（[13-tool-setup.md](13-tool-setup.md) の 6.7 節）。
- **`YARN_` で始まる環境変数は、yarn 2 以降が知らない名前だと、エラーになります**（実機で確認: 4.19.0 [306]）。`config.toml` に書く場合は、yarn 2 以降の設定にある名前だけを使います。
- yarn 1.x の `yarn global add` は、使いません。コマンドの置き場が、npm のグローバルの置き場（prefix）の下の `bin` になり（実機で確認 [305]）、Windows では共有フォルダーと違う場所なので、shim になりません。コマンドを入れるには、`npm install -g` を使います。yarn 2 以降には、`yarn global` がありません（確認済み [306]）。
- Yarn 6 は、ネイティブの実行ファイルで、プロジェクトの `packageManager` に従って版を切り替える仕組み（Yarn Switch）を持ちます。調査時は、リリース候補です（6.0.0-rc.25。確認済み [307]）。同梱しません（8.3 節）。

pnpm:

- **pnpm は、`anyver use pnpm` で入れます**（`pnpm` の節）。ツール `pnpm` に対応するのは、フェーズ 3 です。それより前の版の anyver では、corepack の `pnpm`（`npm install -g corepack`）を使います。
- `npm install -g pnpm` でも入りますが、勧めません。理由は 3 つあります。
  1. npm 12 は、インストール用のスクリプトを、既定では実行しません（確認済み [303]）。pnpm 12 は、スクリプトでネイティブの実行ファイルを組み込むので、スクリプトが実行されないと、起動のたびに Node.js を経由する動きになります。npm は、警告と、`--allow-scripts=pnpm` を付ける方法を表示します（確認済み [299][303]）。
  2. この方法で入れた pnpm の置き場（ストア、キャッシュなど）は、pnpm の既定の場所で、ルートの外になります（7 節）。anyver が置き場をルート内に向けるのは、ツール `pnpm` だけです（DEC-72）。
  3. corepack を入れてある場合は、共有フォルダーに、`pnpm` という名前の起動用のファイルが既にあります。yarn の場合と同じ理由で、エラーになる見込みです（推定 [219]）。
- ツール `pnpm` と、npm や corepack で入れた pnpm の両方がある場合は、ツール `pnpm` が使われます（[05-shim.md](05-shim.md) の 10 節。`anyver doctor` の D-24）。ツール `pnpm` にバージョンを設定していないフォルダーでも、共有フォルダーの `pnpm` は、使われません（素通しか、エラーになります）。ツール `pnpm` は、PC 全体に設定しておきます（オプションなしの `anyver use pnpm`）。
- anyver 以外の方法で入れた npm・yarn・pnpm が PC にある場合の動きは、[12-ecosystem.md](12-ecosystem.md) の 3.8 節にまとめます。

#### そのほかの注意

- **`npm install -g node` は、実行しないでください。** `node` という名前のパッケージは、第三者が公開している、Node.js の実行ファイルを入れるためのものです。共有フォルダーに `node` という名前の起動用のファイルができますが、anyver は、ツール本体の `node` を使い続けます。Node.js のバージョンは、`anyver use node <バージョン>` で変えます。
- `~/.npmrc`（レジストリの認証情報など）は、他の方法で入れた Node.js と共有したままにします。
- npm 12 以降は、依存パッケージのインストールスクリプトが既定で実行されません。anyver の動作とは関係ありませんが、利用者向けの説明書に記載します。

マニフェストの全文（スクリプトの中身を除く）は、[07-manifest.md](07-manifest.md) の Node.js の例にあります。

### `python`（Windows）

| 項目 | 内容 |
|---|---|
| 入手元 | python.org が配布する zip 形式のパッケージ。展開するだけで使えます。標準ライブラリ、tkinter、仮想環境用のランチャー、モジュールとしての pip を含みます。レジストリには何も登録されません。 |
| バージョン一覧 | `https://www.python.org/ftp/python/index-windows.json` [295]。`versions[]` の各要素に `company`、`sort-version`、`url`、`hash.sha256` があり、`next` が続きの JSON を指します。`company` が `PythonCore` で、`url` が `-amd64.zip` で終わる（かつ `t-amd64.zip` で終わらない）要素だけを採用します。 |
| URL | 一覧の `url` をそのまま使います（`[versions.fields]` で取り出します）。 |
| 検証 | 一覧の `hash.sha256`。 |
| 展開 | 先頭フォルダーはありません。 |
| 実行ファイル | `.` と `Scripts` |
| `launch` のコマンド | `pip` と `pip3` は、`python.exe -m pip` として起動します。`python3` は、`python.exe` の別名です。 |
| 環境変数 | `PIP_CACHE_DIR={cache_dir}/pip`、`PYTHONUSERBASE={data_dir}/userbase`、`PYTHONIOENCODING=utf-8`。取り除くもの: `PYTHONHOME` |
| 自動 reshim | 有効 |
| おすすめのバージョン | 最新の系列。ただし、最新の系列が公開されてから半年ほどの間は、1 つ前の系列にします（Linux も同じです）。期間が妥当かどうかは、要検証（V-42）です。 |

- **おすすめのバージョンを 1 つ前の系列にする期間を設けるのは、公開された直後の系列には、ビルド済みのパッケージ（wheel）がそろっていないことがあるためです。** ビルド済みのパッケージがないと、pip はソースからビルドしようとし、Visual Studio Build Tools がない PC ではエラーになります。初めて使う人には、原因が分かりにくい失敗です（推定。[13-tool-setup.md](13-tool-setup.md) の 9 節）。
- **Windows で対象にするのは、3.11.0 以降です**（DEC-43）。zip 形式で配布されているのが 3.11.0 以降だからです（調査時に索引を確認）。3.10 以前は、すべてサポートが終了しており、索引も別の形式（NuGet のパッケージ。tkinter を含みません）を指しているので、対象外とします。バージョン一覧の絞り込み（`url` の末尾が `-amd64.zip`）によって、一覧から除かれます。
- **索引にないバージョンは選べません。** 調査時の索引には、3.11.0〜3.11.9、3.12.0〜3.12.10（3.12.5 を除く）、3.13.0 以降が載っていました。3.11.10 以降と 3.12.11 以降は、python.org が Windows 向けの配布物を公開していない（ソースだけの更新である）ため、ありません。これらの系列でセキュリティの更新が必要な場合は、新しい系列へ移ります。
- **tkinter は、対象のすべてのバージョンで使えます。** zip 形式の配布物は、tkinter、IDLE、仮想環境の機能、pip を含みます（調査時に、3.11.0 から 3.15.3 までの配布物の一覧で確認。調べたバージョンは、[02-research.md](02-research.md) の 7.2 節）。追加の作業は不要です。3.14.7 以降と 3.15 以降は Tcl/Tk 9.0 を使い、配布物の中に `tcl` フォルダーがありません（必要なファイルは DLL に含まれています）。tkinter の有無を、`tcl` フォルダーの有無で判定しないでください。実際の動作は、要検証（V-33）です。
- 配布物の中身は、通常のインストールと同じ構成です（`python.exe`、`pythonw.exe`、`DLLs`、`Lib`、`include`、`libs` など）。**`Scripts` フォルダーと `pip.exe` は含まれていません**（調査時に配布物の一覧で確認）。pip は、モジュールとして `Lib\site-packages` に入っています。
- **`pip` コマンドは、`python.exe -m pip` を直接起動する形で用意します。** `pip.exe` を作る手順が要らず、展開した直後から使えます。ルートを移動しても動きます。
- `Scripts` フォルダーは、pip でコマンドを含むパッケージを入れたときに作られ、自動 reshim で shim に反映されます。**pip で入れたコマンドは、Python のバージョンごとです。** 別のバージョンを指定したプロジェクトでは、そのバージョンにも入れるか、仮想環境を使います。
- pip が作るコマンド（`Scripts\*.exe`）は、Python の場所をフルパスで記録しています。ルートを移動すると動かなくなります。
- 仮想環境（`python -m venv`）は、本物の Python の場所を記録して作られます。仮想環境を有効にすると、その `Scripts` フォルダーが shims より前に置かれるので、shim を通らずに動きます。プロファイルのブロックと shim は、この順序を変えません（[06-shell-integration.md](06-shell-integration.md) の 4 節、[05-shim.md](05-shim.md) の 4 節）。展開しただけの配布物で仮想環境を作れることは、要検証（V-08）です。
- `PYTHONHOME` を取り除くのは、親プロセスから渡された値が別の Python を指していると、標準ライブラリを読み込めずに起動に失敗するためです。
- Windows の `py` ランチャーは、レジストリを見るので、anyver の Python を見つけません。VS Code の Python の拡張機能は、PATH の `python.exe`（shim）を実行して本物の場所を調べます（[12-ecosystem.md](12-ecosystem.md) の 4.3 節）。
- `PYTHONUSERBASE` を設定するのは、他の方法で入れた同じバージョンの Python と、ユーザー単位のパッケージ置き場が混ざらないようにするためです。`pip install --user` で入れたコマンドは、shim の対象にしません。
- ビルド済みの配布物（wheel）がないパッケージを入れるには、Visual Studio Build Tools が必要です。
- **標準入出力の文字コードを、UTF-8 にします**（`PYTHONIOENCODING=utf-8`。DEC-61）。3.14 以前の Python は、パイプやファイルへの出力を、システムの文字コードで行います。日本語の Windows では、932 です（確認済み [269]。実機で確認: 3.12.2）。AI エージェントには、出力を UTF-8 として読むものがあるので、UTF-8 にそろえます（確認済み [274]）。コンソールへの表示は、この変数に関係なく、正しく行われます。調査の結果は、[13-tool-setup.md](13-tool-setup.md) の 3.5 節にあります。
- **ファイルの読み書きの既定の文字コードは、変わりません。** それも UTF-8 にしたい場合は、`config.toml` で `PYTHONUTF8` を指定します（[13-tool-setup.md](13-tool-setup.md) の 6 節）。3.15 以降は、指定がなくても UTF-8 です（確認済み [270]）。
- 標準入出力の文字コードを元に戻すには、`config.toml` の `[tools.python.env]` に `PYTHONIOENCODING = ""` と書きます。
- 索引の項目名（`sort-version`、`next` など）と、一覧の絞り込みの書き方は、要検証（V-08）です。

### `python`（Linux、フェーズ 4）

フェーズ 4 で対応します。`python` の説明をまとめるために、この節に置きます。表には、Windows と違う点を示します。

| 項目 | 内容 |
|---|---|
| 入手元 | python-build-standalone（公式のビルド済み配布物が Linux にないため）。 |
| バージョン一覧 | 内蔵処理 `pbs`。 |
| URL | `https://github.com/astral-sh/python-build-standalone/releases/download/{tag}/cpython-{version}+{tag}-x86_64-unknown-linux-gnu-install_only.tar.gz` |
| 検証 | 同じリリースの `SHA256SUMS`（`sums` 形式）。 |
| 展開 | 先頭フォルダー `python/` を取り除きます。 |
| 実行ファイル | `bin` |
| `launch` のコマンド | ありません。 |
| 環境変数 | `PIP_CACHE_DIR`、`PYTHONUSERBASE` と、取り除く `PYTHONHOME` は、Windows と同じです。`PYTHONIOENCODING` は、設定しません。 |
| 自動 reshim | 有効 |
| おすすめのバージョン | Windows と同じです。 |

内蔵処理 `pbs` の働き:

1. リポジトリのタグ一覧を取得します（タグは `20261215` のような日付です）。
2. 新しい順に、24 個のタグについて、そのリリースの `SHA256SUMS` を取得します。`SHA256SUMS` が 404 のリリースは、配布物がまだそろっていないものとして飛ばします（24 個には数えます。結果はキャッシュに残さず、次に取得するときに、もう一度確かめます）。404 以外の失敗は、ダウンロードの失敗として扱います（[03-architecture.md](03-architecture.md) の 5 節）。リリースの内容は変わらないので、取得できた結果は、期限なしでキャッシュします（置き場は、[03-architecture.md](03-architecture.md) の 7.5 節）。
3. `SHA256SUMS` に載っているファイル名から、現在の OS・CPU 向けの `install_only` のものを探し、バージョンを取り出します。OS・CPU とファイル名の対応（Linux x64 は `x86_64-unknown-linux-gnu`）は、内蔵処理が持ちます。
4. バージョンごとに、それを含む最も新しいタグを対応させて返します（`{tag}` として参照できます）。

1 つのリリースには、系列（3.12、3.13 など）ごとに最新の 1 バージョンしか含まれません。古いパッチバージョンは、過去のリリースをたどった範囲でだけ選べます。

Windows と Linux では入手元が異なるため、選べるバージョンが一致しないことがあります。両方で同じプロジェクトを使う場合は、両方にあるバージョンを選びます。

- **tkinter は、追加の OS のパッケージなしで使えます。** この配布物は Tcl/Tk を同梱し、画面表示用のライブラリも組み込んでいます（調査時に配布物の一覧とビルド手順で確認）。表示先（X サーバー。WSL では WSLg）は必要です。環境変数 `TCL_LIBRARY` の設定は、現在の配布物では不要なので、anyver は設定しません。動作は、要検証（V-33）です。
- Linux では、3.10 以前のバージョンも配布元にありますが、Windows と対象をそろえるため、`min_version` で 3.11.0 より前を一覧から除きます。
- C 拡張をビルドするパッケージには、`build-essential` が必要です。
- たどるリリースの数（24）は、内蔵処理が持つ値です。マニフェストの `params` では変えられません。数が適切かどうかと、仮想環境の動作は、要検証（V-15）です。

## 5. フェーズ 3 のツール

### `java`

| 項目 | 内容 |
|---|---|
| 入手元 | Eclipse Temurin。 |
| バージョン一覧 | 内蔵処理 `adoptium`。 |
| URL | 内蔵処理が返す `{url}` を、そのまま使います。 |
| 検証 | 内蔵処理が返す `{sha256}`（SHA-256。`source = "value"`）。 |
| 展開 | zip（Windows）、tar.gz（Linux）。先頭フォルダーを 1 つ取り除きます。 |
| 実行ファイル | `bin` |
| 環境変数 | `JAVA_HOME={install_dir}` |
| `launch` のコマンド（Windows、JDK 19 以降） | `java` は、`-Dstdout.encoding=UTF-8` と `-Dstderr.encoding=UTF-8` を前に付けて起動します。`javac` と `jar` は、同じ指定に `-J` を付けたものを前に付けて起動します。 |
| コンソールの出力コードページ（Windows、JDK 19 以降） | すべてのコマンドで、実行中だけ 65001 にします（`console_utf8 = ["*"]`）。 |
| おすすめのバージョン | LTS の系列のうち、最も新しいもの。値を決めるときは、Adoptium の API が返す LTS の系列の番号で確かめます。項目名は、要検証（V-11）です。 |

内蔵処理 `adoptium` の働き:

1. `https://api.adoptium.net/v3/info/available_releases` から、提供されている系列の番号を得ます。
2. 系列ごとに `https://api.adoptium.net/v3/assets/feature_releases/<系列>/ga`（OS、CPU、`image_type=jdk`、`vendor=eclipse` を指定）を取得します。
3. 各リリースについて、バージョン、ダウンロード URL（`binary.package.link`）、チェックサム（`binary.package.checksum`）を返します。

- OS と CPU の指定に使う値は、内蔵処理が持ちます。
- バージョンは、API が返す数値から `<major>.<minor>.<security>+<build>` の形（例: `21.0.5+11`）に組み立てます。4 番目の数値がある場合は `21.0.13.1+2` のようになります。API の応答の項目名と、バージョンの組み立て方は、要検証（V-11）です。
- バージョンに `+` が含まれます。フォルダー名と `.anyver` では、そのまま使います。ダウンロードの URL は、内蔵処理が返す `{url}` をそのまま使うので、anyver は変換しません（[07-manifest.md](07-manifest.md) の 5.3 節）。
- 最新のバージョンが、OS・CPU によって異なることがあります。
- 他の配布元（Microsoft、Amazon Corretto、Azul Zulu）は、最初の正式版では扱いません。
- `JAVA_HOME` は、shim が起動するプロセスにだけ設定されます。`JAVA_HOME` を必要とし、shim を通らずに起動されるプログラム（IDE など）には届きません。VS Code の Java の拡張機能は、shim を JDK として認識しないので、設定が必要です（[12-ecosystem.md](12-ecosystem.md) の 4.3 節と 4.5 節）。
- 展開するだけなので、インストーラーが行うレジストリへの登録と `.jar` の関連付けは行われません。Linux で画面を表示するプログラムには、OS のライブラリが必要です。[13-tool-setup.md](13-tool-setup.md) の 4.6 節にまとめます。
- **Windows では、JDK 19 以降の `java`、`javac`、`jar` の出力を、UTF-8 にします**（DEC-61）。Java は、出力先がコンソールのときは、コンソールのコードページで出力します。パイプやファイルのときは、システムの文字コード（日本語の Windows では MS932）で出力します（確認済み [271][284]。実機で確認: JDK 17）。JDK 19 以降には、`stdout.encoding` と `stderr.encoding` を UTF-8 にする公式の指定があります（確認済み [271]）。
- この指定は、コンソールへの出力にも効きます。そのため、コンソールの出力コードページも、あわせて 65001 にします。指定だけを行うと、コードページ 932 のコンソールで文字化けします（実機で確認: JDK 17 の同種の指定）。調査の結果は、[13-tool-setup.md](13-tool-setup.md) の 3.5 節にあります。
- **JDK 18 以前は、変えません。** 公式の指定がありません。内部の指定（`sun.stdout.encoding`）は、`java` と `jar` には効きましたが、`javac` には効きませんでした（実機で確認: JDK 17）。`javac` の出力を UTF-8 にするには、既定の文字コード（`file.encoding`）を変える必要があり、ソースファイルの読み方まで変わります。同梱のマニフェストでは、`[[overrides]]` で、18 以前の `launch` と `console_utf8` を外します。必要な場合の設定例は、[13-tool-setup.md](13-tool-setup.md) の 6 節にあります。
- UTF-8 にする指定が付くのは、shim から起動した場合だけです。`JAVA_HOME` の下の `java.exe` を直接起動するプログラム（IDE、Gradle のデーモンなど）には、付きません。`anyver exec` と `anyver env` の下でも、付きません（本物の `java.exe` が、shim を通らずに起動されるためです）。Gradle のラッパーや `sdkmanager` は、PATH の `java`（shim）で起動されるので、それらが表示する内容には効く見込みです（推定）。JDK 21 と 25 での動きは、要検証（V-49）です。

Windows 向けの `launch` と `console_utf8` は、マニフェストに次のように書きます。

```toml
[platforms.windows-x64.bins]
console_utf8 = ["*"]

[platforms.windows-x64.bins.launch]
java  = ["{install_dir}/bin/java.exe",  "-Dstdout.encoding=UTF-8",   "-Dstderr.encoding=UTF-8"]
javac = ["{install_dir}/bin/javac.exe", "-J-Dstdout.encoding=UTF-8", "-J-Dstderr.encoding=UTF-8"]
jar   = ["{install_dir}/bin/jar.exe",   "-J-Dstdout.encoding=UTF-8", "-J-Dstderr.encoding=UTF-8"]

# JDK 18 以前には、公式の指定がないので、何もしない
[[overrides]]
versions = "<19.0.0"
platforms = ["windows-x64"]
bins = { launch = {}, console_utf8 = [] }
```

### `dotnet`

| 項目 | 内容 |
|---|---|
| バージョン一覧 | 内蔵処理 `dotnet`。 |
| URL | 内蔵処理が返す `{url}` を、そのまま使います。 |
| 展開 | zip（Windows）、tar.gz（Linux）。先頭フォルダーはありません。 |
| 検証 | 内蔵処理が返す `{sha512}`（SHA-512。`source = "value"`）。 |
| 実行ファイル | `.` |
| 共有フォルダー | `{data_dir}/home/.dotnet/tools`（`dotnet tool install -g` で入れたコマンド。全バージョンで共有） |
| 環境変数 | `DOTNET_ROOT={install_dir}`、`DOTNET_MULTILEVEL_LOOKUP=0`、`DOTNET_CLI_HOME={data_dir}/home`、`NUGET_PACKAGES={data_dir}/nuget-packages`、`NUGET_HTTP_CACHE_PATH={cache_dir}/nuget-http`、`DOTNET_ADD_GLOBAL_TOOLS_TO_PATH=0` |
| 自動 reshim | 有効 |
| おすすめのバージョン | LTS の系列のうち、最も新しいもの。値を決めるときは、リリース情報の索引にある、系列ごとのサポートの種類で確かめます。項目名は、要検証（V-12）です。 |
| 案内（Linux） | 必要な OS のパッケージ。 |

内蔵処理 `dotnet` の働き:

1. `https://builds.dotnet.microsoft.com/dotnet/release-metadata/releases-index.json` から、チャネルごとの `releases.json` の URL を得ます。
2. 各 `releases.json` の `releases[].sdks[]` から、SDK のバージョンと、`files[]` のうち現在の OS・CPU に合うもの（`rid` が `win-x64` または `linux-x64` で、zip または tar.gz）の `url` と `hash` を返します。

- リリース情報の項目名（`releases[].sdks[]`、`files[]`、`rid`、`hash` など）は、要検証（V-12）です。OS・CPU と `rid` の対応（`win-x64`、`linux-x64`）は、内蔵処理が持ちます。
- **1 つのバージョンが、1 つの独立した .NET のフォルダーになります。** .NET 本来の「1 つのフォルダーに複数の SDK を並べる」構成は取りません。そのため、プロジェクトの `global.json` が別のバージョンを要求する場合はエラーになります。`.anyver` を `global.json` に合わせます。
- `DOTNET_ADD_GLOBAL_TOOLS_TO_PATH=0` は、.NET が初回実行時にユーザー PATH を変更することを防ぎます。
- **.NET の SDK には、自分自身を更新するコマンドがありません。** `dotnet sdk check` は、状態を表示するだけです。`dotnet workload install` と `dotnet workload update` は、その SDK のインストール先に書き込むので、バージョンごとです。SDK の導入と更新を行う別のツール（`dotnetup`）は、ユーザーフォルダーに SDK を入れ、シェルの設定を変更するので、anyver の `dotnet` とは併用しません。
- `NUGET_HTTP_CACHE_PATH` は、NuGet がダウンロードした情報のキャッシュを、ユーザーフォルダーではなくルート内に置くためのものです。
- Ubuntu では、OS のパッケージ（`libicu74`、`libssl3` など）が必要です。インストール後の案内に表示します。利用状況の送信を止める設定などは、利用者が `config.toml` に書きます（[13-tool-setup.md](13-tool-setup.md) の 4.7 節）。
- ビルドサーバーのプロセスが残っていると、アンインストール時にファイルが使用中になることがあります。
- **ビルドした実行ファイル（`app.exe`）を直接起動すると、.NET の実行環境が見つからないことがあります。** 実行ファイルは `DOTNET_ROOT`、次に PC の既定の場所から実行環境を探しますが、`DOTNET_ROOT` は shim が起動するプロセスにしか設定されないためです。`dotnet run`、`dotnet app.dll`、または `anyver exec -- .\app.exe` で実行します。説明書に記載します。
- 同梱のマニフェストでは、`DOTNET_ROOT(x86)` と `DOTNET_ROOT_X64` を取り除きません。親プロセスから受け取った値が .NET の動作に影響するかどうか（取り除く必要があるか）は、要検証（V-29）です。影響する場合は、`[env]` の取り除くものに足します。
- VS Code の C# の拡張機能は、shim のままでは SDK を見つけられない可能性があります（[12-ecosystem.md](12-ecosystem.md) の 4.3 節。要検証（V-26））。

Linux 向けの案内の文面は、次のとおりです。パッケージ名は、Ubuntu 24.04 のものです（確認済み [166]）。

```toml
[platforms.linux-x64.notes]
en = "On Ubuntu, .NET needs OS packages: sudo apt install libicu74 libssl3 libgssapi-krb5-2 zlib1g ca-certificates tzdata"
ja = "Ubuntu では、OS のパッケージが必要です: sudo apt install libicu74 libssl3 libgssapi-krb5-2 zlib1g ca-certificates tzdata"
```

### `rust`

| 項目 | 内容 |
|---|---|
| バージョン一覧 | `https://static.rust-lang.org/manifests.txt` から、`channel-rust-<バージョン>.toml` に一致する部分を取り出します（`text`）。 |
| インストール | 内蔵処理 `rustup`。 |
| 実行ファイル | インストール先にはありません（`dirs` は空）。 |
| 共有フォルダー | `{data_dir}/cargo/bin`（rustup の中継用の実行ファイルと、`cargo install` で入れたコマンド。全バージョンで共有） |
| 環境変数 | `RUSTUP_HOME={data_dir}/rustup`、`CARGO_HOME={data_dir}/cargo`、`RUSTUP_TOOLCHAIN={version}-{opt.host}` |
| 選択肢 | `host`（ツールチェーンの種類）。Windows の既定は `x86_64-pc-windows-gnu`、Linux は `x86_64-unknown-linux-gnu`。受け付ける値は、内蔵処理 `rustup` が検査します。 |
| 自動 reshim | 有効 |
| 案内 | Windows: C や C++ を含むクレートには `winlibs` が必要なこと。`winlibs` は、PC 全体に設定したままにすること。`clang` や libclang も使う場合は、代わりに `winlibs-llvm` を入れること。Linux: リンクに C コンパイラー（`build-essential`）が必要なこと。文面は、[07-manifest.md](07-manifest.md) の Rust の例にあります。 |

Rust は、公式の管理ツール rustup に任せます。anyver は、rustup をルート内に閉じ込めて使います。

内蔵処理 `rustup` の働き:

インストールは、次の順に行います。受け取る `params` は、`host`（必須）と `profile` です。同梱のマニフェストは、`profile` に `default` を渡します。

1. `host` を検査します。受け付けるのは、Windows x64 では `x86_64-pc-windows-gnu` と `x86_64-pc-windows-msvc`、Linux x64 では `x86_64-unknown-linux-gnu` です。それ以外は、エラーにします。`x86_64-pc-windows-gnullvm` は、対象にしません（[02-research.md](02-research.md) の 7.4.1 節）。マニフェストには、選べる値を限定する項目がないので、値を使う内蔵処理が検査します（DEC-65）。
2. `{data_dir}/cargo/bin/rustup` がなければ、rustup を用意します。`https://static.rust-lang.org/rustup/dist/<host>/rustup-init{exe}` をダウンロードし、同じ場所の `.sha256` で検証します。`RUSTUP_HOME` と `CARGO_HOME` を設定したうえで、`-y --no-modify-path --default-toolchain none --profile minimal --default-host <host>` を付けて実行します。
3. rustup の自己更新を止めます。`rustup set auto-self-update disable` を実行します。
4. `rustup toolchain install <バージョン>-<host> --profile <profile>` を実行します。
5. ホストが `x86_64-pc-windows-gnu` で、`{data_dir}/cargo/config.toml` がなければ、「cargo の設定ファイル」の内容で作ります。
6. インストール先のフォルダーを作り、目印のファイル `anyver-rustup.txt` を置きます。中身は、ツールチェーンの名前（`<バージョン>-<host>`）の 1 行です。ツールチェーンの実体は `{data_dir}/rustup` にあるので、インストール先には、このファイルだけがあります。anyver は、このファイルを読みません。
7. 「ツール本体のコマンド」として、rustup が作る中継用の実行ファイルの名前を返します。`rustup`、`cargo`、`rustc`、`rustdoc`、`rustfmt`、`cargo-fmt`、`cargo-clippy`、`clippy-driver`、`rust-analyzer` などです。`cargo/bin` の中で、`rustup` と同じ大きさのファイルが、これに当たります。

アンインストールでは、`rustup toolchain uninstall <バージョン>-<host>` を実行します。`<host>` は、インストール記録に保存された値です。インストール先のフォルダーは、その後で削除されます。

- インストールとアンインストールの流れ（排他ロックの範囲、途中で失敗した場合の扱い）は、[07-manifest.md](07-manifest.md) の 6.3 節に定めます。内蔵処理によるインストールは、全体を排他ロックの中で行います。その間、ほかの書き込みを行うコマンドは、30 秒待って取れなければ、終了コード 7 で終了します。shim による起動は、影響を受けません。上の手順は、途中で失敗した後にもう一度実行しても成功するように作ります。データフォルダーに入ったもの（rustup、途中まで入ったツールチェーン）は、失敗しても残します。
- `rustup-init` を `-y` で実行したときの動き（Visual Studio の導入を促す場合の扱い）は、要検証（V-13）です。
- **`profile` は、`default` に固定です。** 利用者が変える選択肢は、ありません。`default` は、`rustfmt` と `clippy` を含みます。標準ライブラリのソース（`rust-src`）は含みません。VS Code の rust-analyzer は、なければ `rustup component add rust-src` を自動で実行します。手順 2 の `--profile minimal` は、ツールチェーンを入れない初期化のための指定で、手順 4 の `profile` とは別です。
- `cargo` や `rustc` の shim は、rustup が `cargo/bin` に置く中継用の実行ファイルを起動します。どのツールチェーンを使うかは、環境変数 `RUSTUP_TOOLCHAIN` で rustup に伝えます。
- **`cargo install` で入れたコマンドは、同じ `cargo/bin` に入ります。** 単体の実行ファイルなので、Rust のバージョンを切り替えても動きます。利用者が環境変数 `CARGO_INSTALL_ROOT` を設定している場合は、行き先がそちらになり、shim は作られません。
- `cargo` から `rustc` が呼ばれるとき、rustup の中継は、`cargo/bin` が PATH になければ先頭に加え、`RUSTUP_TOOLCHAIN` を子へ引き継ぎます。cargo は、条件がそろえば中継を通さずにツールチェーンの `rustc` を直接起動します。anyver の shim と組み合わせた場合の動きは、要検証（V-24）です。
- `rustup` も shim になります。`rustup component add` と `rustup target add` は、その場所で有効なバージョンに対して働きます。
- **バージョンの追加、切り替え、削除には、rustup のコマンドを使わず、`anyver use rust <バージョン>` と `anyver uninstall rust` を使います。** rustup のコマンド（`default`、`override set`、`toolchain install`、`update`、`self update`、`self uninstall`）の、anyver の下での動きと、代わりの方法は、[12-ecosystem.md](12-ecosystem.md) の 3.7 節の表に定めます（rustup 1.29.4 のソースと文書で確認 [232][233]。anyver の下での動きは、要検証（V-13））。
- 内蔵処理の作りから、次のようになります。anyver が設定する `RUSTUP_TOOLCHAIN` が優先されるので、`rustup default` と `rustup override set` は、成功しますが、効きません。バージョン番号を最後まで指定して入れたツールチェーンは、`rustup update` の対象になりません。rustup 自身の更新は、手順 3 で止めてあります。`rustup self uninstall` は、Rust のデータ（`<ルート>\data\rust` の中のすべて）を削除するので、anyver の記録と食い違います。実行してしまった場合は、`anyver uninstall rust --all` で記録を片付けてから、入れ直します。
- anyver は、rustup を `--no-modify-path` を付けて入れます。この場合、rustup は、ユーザー PATH も、レジストリのアンインストール用のキーも作りません（rustup のソースで確認 [232]。要検証（V-13））。
- **anyver で `rust` のバージョンを設定している場合、プロジェクトの `rust-toolchain.toml` よりも anyver の設定が優先されます**（rustup の仕様で、環境変数が設定ファイルより優先されるためです）。両方を使う場合は、同じバージョンを書きます。
- **Windows の既定を `gnu` にする理由**: `msvc` は、Visual Studio Build Tools が別途必要です。`gnu` は、追加のソフトウェアなしで基本的なビルドができます。
- `host` を変えても、インストール済みのバージョンは、入れたときの `host` を使い続けます（インストール記録に保存されているためです）。変える場合は、アンインストールして入れ直します。1 つのバージョンに入れられる `host` は 1 種類です。
- shim から中継用の実行ファイルを経て本物が起動するので、プロセスが 2 つ増えます。
- rustup が入れるツールチェーンの実体は `{data_dir}/rustup` の下にあり、パスにはルートが含まれます。ルートに空白があっても、rustup は動きます。gnu でのリンクに使うツールが、空白を含むパスで失敗する不具合（Rust 1.94 と 1.95。1.96.0 で修正）は、プロジェクトのパスについてのものです。ルートのパスは関係しません（確認済み [144][294]）。プロジェクトのパスの注意は、[13-tool-setup.md](13-tool-setup.md) の 3.1 節にあります。

#### gnu と WinLibs（Windows）

gnu の Rust には、リンク専用の最小限の MinGW が同梱されています。**Rust だけで書かれたプロジェクトは、他に何も入れなくてもビルドできます。** C や C++ を含むクレート、CMake を使うクレート、リソースを埋め込むクレートには、完全な MinGW が必要です。anyver では、MinGW のツール（`winlibs` または `winlibs-llvm`）を使います（DEC-44、DEC-62）。

- MinGW のツールは、Rust と一緒に自動では入りません。必要になったら `anyver use winlibs` で入れます（PC 全体に設定されます）。インストール後の案内に表示します。
- `clang` や libclang（bindgen が使います）も必要な場合は、`winlibs` の代わりに、LLVM を含む `winlibs-llvm` を入れます。
- **rustc は、PATH に `x86_64-w64-mingw32-gcc.exe` があると、同梱のリンカーをやめて、それでリンクします。** ファイルがあるかどうかだけで決めます。MinGW のツールを入れると、この名前の shim が常に PATH にあります。そのため、MinGW のツールを入れた後は、Rust を使うすべての場所で、そのバージョンが設定されている必要があります。設定されていない場所では、リンクが失敗します。**PC 全体に設定しておけば（グローバル設定）、この問題は起こりません**（`winlibs` の節）。`anyver doctor` の D-22 が、この状態を検出します。
- MinGW のツールのバージョンが設定されている場所では、rustc のリンクも、クレートの中の C のコンパイルも、shim を通って同じ WinLibs を使います。
- Rust 1.101 以降は、外部の MinGW に Binutils 2.44 以上を求めます。
- 状態ごとの動き、必要になる場面の一覧、根拠は、[13-tool-setup.md](13-tool-setup.md) の 4.1 節にあります。

#### cargo の設定ファイル（Windows、gnu）

内蔵処理 `rustup` は、ホストが `x86_64-pc-windows-gnu` の Rust をインストールするとき、`{data_dir}/cargo/config.toml`（`<ルート>\data\rust\cargo\config.toml`）がなければ、次の内容で作ります（DEC-45）。

```toml
[target.x86_64-pc-windows-gnu]
rustflags = [
  "-C", "link-arg=-Wl,--exclude-libs=ALL",
  "-C", "link-arg=-Wl,--exclude-all-symbols",
  "-C", "link-arg=-Wl,--allow-multiple-definition",
]
```

- gnu でのリンク時に起こるエラー（エクスポートするシンボルの数の上限超え、重複定義）を避けるための設定です。エラーメッセージからはこの設定が必要だと分からないので、既定で書きます。
- **ファイルが既にある場合は、何も変更しません。** 利用者が編集した内容を保ちます。設定を外したい場合は、ファイルを削除せず、該当する表を消して残します。
- ファイルを作った場合は、インストール後の案内の後に、場所と内容を知らせる次の文を加えます（`<パス>` は、作ったファイルのフルパスです）。
  - 英語: `Created the cargo config file with three linker options for gnu: <パス>`
  - 日本語: `cargo の設定ファイルを作りました（gnu 向けのリンカーのオプション 3 つ）: <パス>`
- このファイルはルート内にあり、anyver の `cargo` だけが読みます。他の方法で入れた Rust には影響しません。
- **副作用があります。** プロジェクトの `[build] rustflags` が読まれなくなる、本当の重複定義もエラーにならない、などです。内容と、プロジェクトでオプションを足すときの書き方は、[13-tool-setup.md](13-tool-setup.md) の 4.1 節にあります。説明書に載せます。
- どの種類のプロジェクトでこの設定が必要になるかは、要検証（V-31）です。

#### msvc 版を使う場合（Windows）

| 方法 | 手順 |
|---|---|
| ホストを msvc にする | `config.toml` の `[tools.rust.options]` に `host = "x86_64-pc-windows-msvc"` を書いてから、Rust をインストールします。PC 全体で msvc を使う場合に向きます。 |
| gnu のまま、ビルドの対象に msvc を追加する | `rustup target add x86_64-pc-windows-msvc` を実行し、プロジェクトの `.cargo/config.toml` に `[build] target = "x86_64-pc-windows-msvc"` を書きます。プロジェクトごとに使い分ける場合に向きます。 |

どちらも、Visual Studio Build Tools を利用者が別途入れる必要があります。ホストが msvc の場合は、MinGW のツールは不要で、上の cargo の設定ファイルも作りません。

#### そのほか

- sccache を使う場合は、`cargo install sccache` で入れ、`config.toml` の `[tools.rust.env]` に `RUSTC_WRAPPER = "sccache"` を書きます（[13-tool-setup.md](13-tool-setup.md) の 6 節）。
- gnu の成果物を VS Code でデバッグするには、CodeLLDB の拡張機能、または WinLibs に含まれる gdb を使います（[12-ecosystem.md](12-ecosystem.md) の 4.4 節）。
- Linux では、リンクに C コンパイラーが必要です（`build-essential`）。インストール後の案内に表示します。
- Windows 向けの案内は、gnu のホストを前提にした内容です。ホストを msvc に変えた場合には当てはまりませんが、同じ文を表示します。案内の出し分けは、行いません（仕様を増やさないためです）。

マニフェストの全文は、[07-manifest.md](07-manifest.md) の Rust の例にあります。

### `cmake`

| 項目 | 内容 |
|---|---|
| バージョン一覧 | `https://github.com/Kitware/CMake` のタグ（`v<バージョン>`）。 |
| 対象のバージョン | 3.20.0 以降（`min_version = "3.20.0"`）。 |
| URL | `https://github.com/Kitware/CMake/releases/download/v{version}/cmake-{version}-{os}-{arch}.{ext}`（`windows-x86_64.zip`、`linux-x86_64.tar.gz`）。 |
| 検証 | 同じリリースの `cmake-{version}-SHA-256.txt`（`sums` 形式）。 |
| 展開 | 先頭フォルダーを 1 つ取り除きます。 |
| 実行ファイル | `bin` |

- **3.20.0 より古いバージョンは、対象外です。** ファイル名の形が異なるためです。同梱のマニフェストでは、`min_version = "3.20.0"` で、一覧から除きます。古いバージョンのファイル名の形は、要検証（V-14）です。古いバージョンに対応する場合は、形を確かめたうえで、`[[overrides]]` を足します。[07-manifest.md](07-manifest.md) の CMake の例の `[[overrides]]` は、書き方を示すためのもので、同梱のマニフェストには含めません。
- CMake は、構成時に見つけたコンパイラーのフルパスを記録します。shim のパスが記録されるので、その後のビルドも shim を通ります。
- Visual Studio のない Windows では、ジェネレーターを指定しないと構成に失敗することがあります。`-G Ninja` を付けるか、`config.toml` で `CMAKE_GENERATOR` を指定します（[13-tool-setup.md](13-tool-setup.md) の 4.8 節）。同梱のマニフェストでは設定しません。

### `ninja`

| 項目 | 内容 |
|---|---|
| バージョン一覧 | `https://github.com/ninja-build/ninja` のタグ（`v<バージョン>`）。 |
| URL | `https://github.com/ninja-build/ninja/releases/download/v{version}/{asset}`（`ninja-win.zip`、`ninja-linux.zip`）。 |
| 検証 | チェックサムのファイルがないので、GitHub の API が返すダイジェストを使います（`source = "github"`）。 |
| 展開 | zip の中身は実行ファイル 1 つです。先頭フォルダーはありません。Linux では実行権限を保ちます。 |
| 実行ファイル | `.` |
| コンソールの出力コードページ（Windows） | 実行中だけ 65001 にします（`console_utf8 = ["ninja"]`。1.11 以降）。 |

Ninja から大量にコンパイラーを起動するビルドでは、`anyver exec -- ninja` を使うと、コンパイラーの起動が shim を通らなくなり、速くなります。

- **Ninja は、1.11 から、Windows でも UTF-8 で出力します。** 実行ファイルに、文字コードを UTF-8 にする指定が埋め込まれています（確認済み [258][259]）。コンソールのコードページは、自分では変えません（確認済み [260]）。コードページ 932 のコンソールでは、ビルドの説明やパスの日本語が文字化けします（実機で確認: 1.11.1）。配布元は、表示のために、コードページを 65001 にするよう案内しています [258]。anyver では、shim が、実行中だけ出力コードページを 65001 にします（[05-shim.md](05-shim.md) の 6.4 節。DEC-60）。`anyver exec` の下でも、切り替えます（[04-cli.md](04-cli.md) の `exec`）。
- Ninja が起動したコマンドの出力は、Ninja が、そのままコンソールへ書きます。切り替えの間は、GCC（UTF-8 で出力）も、cmd（コンソールのコードページで出力）も、UTF-8 でそろいます（実機で確認: Ninja 1.11.1 と、WinLibs の GCC 15.1.0）。
- **日本語版の Visual C++ と組み合わせる場合は、注意が必要です。** 切り替えによって、ヘッダーの依存関係の検出が働かなくなるおそれがあります（推定。[13-tool-setup.md](13-tool-setup.md) の 4.8 節。要検証（V-48））。
- 切り替えをやめるには、`config.toml` の `[tools.ninja]` に `console_utf8 = []` と書きます。1.11 より前のバージョンは、`[[overrides]]` で対象から外します。
- WinLibs に同梱の `ninja.exe` には、UTF-8 の指定が埋め込まれていません。UTF-8 で書いた `build.ninja` の、日本語を含むコマンドが、正しく実行されませんでした（実機で確認: WinLibs 15.1.0）。`ninja` のツールにもバージョンを設定しておけば、そちらが使われます（ツール名の辞書順）。

### `winlibs`（Windows のみ）

| 項目 | 内容 |
|---|---|
| 入手元 | `https://github.com/brechtsanders/winlibs_mingw` |
| バージョン一覧 | タグ。`<GCC><スレッド>-<MinGW-w64>-<crt>-r<番号>`（例: `16.2.0posix-14.0.0-ucrt-r2`）の形に一致するものだけを採用します。スレッドの方式は、`posix` と `mcf` を対象にします（`win32` は対象外です）。タグ全体をバージョンとします（正規表現は、下のマニフェスト）。 |
| URL | `https://github.com/brechtsanders/winlibs_mingw/releases/download/{tag}/winlibs-x86_64-{threads}-seh-gcc-{gcc}-mingw-w64{crt}-{mingw}-r{rev}.zip`。`{threads}`、`{gcc}`、`{crt}`、`{mingw}`、`{rev}` は、`pattern` の名前付きグループから得る置換です。 |
| 検証 | URL に `.sha256` を付けたファイル（`format = "raw"`）。中身は `<16 進文字列>  <ファイル名>` の 1 行です（調査時に確認）。1 行だけなので、最初の語を使う `raw` で読みます。 |
| 展開 | zip。先頭フォルダー `mingw64/` を取り除きます。 |
| 実行ファイル | `bin` |
| パスの制限 | `plain_path = true`（配布元が、空白を含まない場所に置くよう指定しています） |
| コンソールの出力コードページ | GCC のコマンド（`gcc`、`g++`、`c++`、`cpp`、`gfortran` と、`x86_64-w64-mingw32-` で始まる同じ名前のもの）で、実行中だけ 65001 にします（`console_utf8`。GCC 13 以降）。 |
| 案内 | PC 全体に設定しておくことを勧める文を、インストール後に表示します。 |

- **gnu の Rust と、Go の cgo が使う C コンパイラーです。** オプションなしの `anyver use winlibs` で入れて、PC 全体に設定しておくことを勧めます。`anyver install` で入れただけの場合や、`-l` でプロジェクトにだけ設定した場合は、設定のない場所で、Rust のリンクと、cgo を使うビルドが失敗します。shim は、バージョンを設定していない場所でも PATH 上にあり、Rust、Go、CMake が、それを見つけて動作を変えるためです（[13-tool-setup.md](13-tool-setup.md) の 3.7 節）。`winlibs-llvm` でも、同じです。
- バージョンの文字列に、スレッドの方式（`posix`、`mcf`）と C ランタイムの種類（`ucrt`、`msvcrt`）が含まれます。配布元は、Windows 10 以降に `posix` と `ucrt` を勧めています。
- **バージョンを省略した場合は、通常、最も新しい GCC の、posix・ucrt のものが入ります。** バージョンの比較規則（[04-cli.md](04-cli.md) の「ツール名とバージョンの指定」）では、同じ GCC のバージョンの中で、`posix` が `mcf` より新しく、`ucrt` が `msvcrt` より新しいと判定されるためです。`anyver use winlibs 16.2.0` のように、GCC のバージョンだけを指定した場合も、同じです（前方一致。DEC-63）。別の種類を使う場合は、`anyver list winlibs --remote` で確かめ、`16.2.0mcf` のように種類まで指定するか、バージョンを完全な形で指定します。
- スレッドの方式が `win32` の配布物は、対象にしません（DEC-62）。比較規則では `posix` より新しいと判定されるので、最新の GCC に `win32` 版が公開されると、バージョンを省略したときに、そちらが入ってしまうためです。`win32` 版のタグは、調査時までに 1 件しかありません（確認済み [289]）。
- タグの形は、時期によって違います。2023 年以前のタグにはスレッドの方式がなく、最も古いものには C ランタイムの種類もありません。末尾に CPU の種類（`x86-64-v3`、`x86-64-v4`）が付くタグも、2 件あります（確認済み [289]）。これらは、`pattern` に一致しないので、対象外です。
- **WinLibs には、LLVM を含む配布物もあります。`winlibs` は、LLVM を含まない配布物だけを対象にします。** LLVM を含む配布物は、別のツール `winlibs-llvm` として扱います（`winlibs-llvm` の節。DEC-62）。`clang` や libclang が必要な場合は、`winlibs` の代わりに、`winlibs-llvm` を使います。
- 調査時には、LLVM を含むリリース（タグに LLVM のバージョンが入るもの）の中に、LLVM を含まない配布物も置かれていました（`16.2.0` の posix・ucrt の r3 は、そこにしかありません）。`winlibs` は、LLVM のバージョンが入らないタグだけを一覧にするので、このリビジョンの LLVM を含まない配布物は、選べません。選べないままとするのが、既定です。選べるようにするかどうかは、フェーズ 3 で判断します（要検証（V-16））。
- 配布物は大きく（zip で約 280 MB）、`bin` には `gcc` のほかに、`gdb`、`mingw32-make`、`windres`、`cmake`、`ninja`、`ccache` など多数のコマンドが含まれます。`cmake` と `ninja` は、同名のツールにもバージョンを設定している場合、そちらが使われます（ツール名の辞書順）。
- **GCC は、13 から、Windows で UTF-8 で出力します。** 実行ファイルに、文字コードを UTF-8 にする指定が埋め込まれています（確認済み [262]）。GCC 13〜15 は、コンソールへもバイト列のまま書くので、コードページ 932 のコンソールでは、日本語のファイル名などが文字化けします（実機で確認: WinLibs の GCC 15.1.0）。GCC 16 は、コンソールへは Unicode の API で書くので、直接実行した場合は文字化けしません（確認済み [263]）。Ninja などを介した場合は、16 以降も UTF-8 のバイト列になります。anyver では、GCC のコマンドに限り、shim が、実行中だけ出力コードページを 65001 にします（[05-shim.md](05-shim.md) の 6.4 節。DEC-60）。
- 切り替えの対象は、GCC のコマンドのうち、UTF-8 の指定が埋め込まれているものです（WinLibs 15.1.0 では、`gcc`、`g++`、`c++`、`cpp`、`gfortran` と、`x86_64-w64-mingw32-` で始まる同じ名前のもの）。`ctags` にも指定が埋め込まれていますが、GCC のコマンドではないので、対象にしません。`mingw32-make`、`ld`、`gdb`、`windres` などは、システムの文字コードで出力するので、対象にしません。GCC が呼び出したリンカー（`ld`）が、日本語を含むメッセージを出した場合は、切り替えの間なので、文字化けします。
- GCC 12 以前には、UTF-8 の指定がありません。`[[overrides]]` で、13 より前のバージョンの `console_utf8` を空にします。バージョンの文字列（`12.3.0posix-...`）の比較が意図どおりになることは、要検証（V-47）です。
- **ビルドした実行ファイルを直接実行すると、DLL が見つからずに起動しないことがあります。** C++ のランタイムなどを動的にリンクした実行ファイルは、WinLibs の `bin` にある DLL を必要としますが、shims フォルダーには DLL がありません。`-static` を付けてリンクするか、`anyver exec -- <実行ファイル>` で実行します（[13-tool-setup.md](13-tool-setup.md) の 3.6 節）。

マニフェストの全文は、次のとおりです。

```toml
schema = 1
name = "winlibs"
display_name = "WinLibs (GCC + MinGW-w64)"
description = "GCC and MinGW-w64 toolchain for Windows (WinLibs build without LLVM)"
homepage = "https://winlibs.com/"
plain_path = true          # 配布元が、空白を含まない場所に置くよう指定している

[platforms.windows-x64]

[versions]
type = "git-tags"
repo = "https://github.com/brechtsanders/winlibs_mingw"
# タグ全体をバージョンにする。内側のグループは、URL の組み立てに使う置換になる。
# LLVM のバージョンが入るタグ、スレッドの方式が win32 のタグ、古い形のタグは、一致しない
pattern = '^(?P<version>(?P<gcc>\d+\.\d+\.\d+)(?P<threads>posix|mcf)-(?P<mingw>\d+\.\d+\.\d+)-(?P<crt>ucrt|msvcrt)-r(?P<rev>\d+))$'

[install]
type = "archive"
url = "https://github.com/brechtsanders/winlibs_mingw/releases/download/{tag}/winlibs-x86_64-{threads}-seh-gcc-{gcc}-mingw-w64{crt}-{mingw}-r{rev}.zip"
strip_components = 1       # 先頭フォルダー mingw64/ を取り除く

[install.checksum]
algorithm = "sha256"
source = "url"
url = "https://github.com/brechtsanders/winlibs_mingw/releases/download/{tag}/winlibs-x86_64-{threads}-seh-gcc-{gcc}-mingw-w64{crt}-{mingw}-r{rev}.zip.sha256"
format = "raw"

[bins]
dirs = ["bin"]
# 実行中だけ、コンソールの出力コードページを 65001 にするコマンド（GCC のコマンド）
console_utf8 = [
  "gcc", "g++", "c++", "cpp", "gfortran",
  "x86_64-w64-mingw32-gcc", "x86_64-w64-mingw32-g++", "x86_64-w64-mingw32-c++",
  "x86_64-w64-mingw32-cpp", "x86_64-w64-mingw32-gfortran",
]

# GCC 12 以前は、UTF-8 で出力しないので、切り替えない
[[overrides]]
versions = "<13.0.0"
bins = { console_utf8 = [] }

[notes]
en = """
Keep winlibs set for the whole PC (the default of "anyver use"): anyver use winlibs {version}
Where winlibs is installed but not set, Rust fails to link and cgo builds fail."""
ja = """
winlibs は、PC 全体に設定しておいてください（anyver use の既定）: anyver use winlibs {version}
winlibs を入れてあるのに設定していない場所では、Rust のリンクと、cgo を使うビルドが失敗します。"""
```

- `pattern` の名前付きグループから得る置換（`{gcc}`、`{threads}`、`{mingw}`、`{crt}`、`{rev}`）と `{tag}` を使えるのは、`[install]` の中だけです（[07-manifest.md](07-manifest.md) の 5.2 節）。上のマニフェストでは、`[install]` の `url` と、`[install.checksum]` の `url` だけで使っています。
- `console_utf8` に書いた名前のうち、そのバージョンの `bin` にないものは、インストール記録に入りません（[07-manifest.md](07-manifest.md) の 4.6 節）。
- `[[overrides]]` の条件 `<13.0.0` は、バージョンの文字列の先頭にある GCC のバージョンで決まります（`12.3.0posix-...` は当たり、`13.1.0posix-...` は当たりません）。
- 案内の `{version}` は、インストールしたバージョンに置き換わります。バージョンを省略した `anyver use winlibs` は、最新版を選ぶので、入れたものが最新版でない場合に、別の版をダウンロードします（[13-tool-setup.md](13-tool-setup.md) の 3.7 節）。`winlibs-llvm` の案内も、同じです。

### `winlibs-llvm`（Windows のみ）

WinLibs の、LLVM を含む配布物です。`winlibs` の内容に、`clang`、`clang++`、`clangd`、`clang-format`、`clang-tidy`、`lld`、`lldb`、`llvm-config`、`libclang.dll` などを加えたものです（確認済み [246]）。`clang` や libclang が必要な場合に、`winlibs` の代わりに使います（DEC-62）。

この資料と、[12-ecosystem.md](12-ecosystem.md)、[13-tool-setup.md](13-tool-setup.md) では、`winlibs` と `winlibs-llvm` をまとめて、「MinGW のツール」と呼びます。設定するのは、どちらか一方です。

| 項目 | 内容 |
|---|---|
| 入手元 | `winlibs` と同じです（`https://github.com/brechtsanders/winlibs_mingw`）。 |
| バージョン一覧 | タグ。`<GCC><スレッド>-<LLVM>-<MinGW-w64>-<crt>-r<番号>`（例: `16.2.0posix-23.1.3-14.0.0-ucrt-r3`）の形に一致するものだけを採用します。スレッドの方式は、`posix` と `mcf` を対象にします。タグ全体をバージョンとします（正規表現は、下のマニフェスト）。 |
| URL | `https://github.com/brechtsanders/winlibs_mingw/releases/download/{tag}/winlibs-x86_64-{threads}-seh-gcc-{gcc}-llvm-{llvm}-mingw-w64{crt}-{mingw}-r{rev}.zip` |
| 検証 | URL に `.sha256` を付けたファイル（`format = "raw"`）。ファイルがあることは、確認済みです [293]。中身の形式は、`winlibs` と同じ見込みです（推定。要検証（V-50））。 |
| 展開 | zip。先頭フォルダー `mingw64/` を取り除きます。 |
| 実行ファイル | `bin` |
| 環境変数 | `LIBCLANG_PATH={install_dir}/bin` |
| パスの制限 | `plain_path = true` |
| コンソールの出力コードページ | `winlibs` と同じです（GCC のコマンドだけ）。`clang` などの LLVM のコマンドは、対象にしません。 |
| 案内 | PC 全体に設定しておくこと、`winlibs` と同時に設定しないこと、libclang を使うビルドの方法を、インストール後に表示します。 |

マニフェストは、`winlibs` のものと、次の部分だけが違います。`[bins]` と `[[overrides]]` は、同じです。

```toml
name = "winlibs-llvm"
display_name = "WinLibs with LLVM (GCC + LLVM + MinGW-w64)"
description = "GCC, LLVM/Clang and MinGW-w64 toolchain for Windows (WinLibs build with LLVM)"

[versions]
# LLVM のバージョンが入るタグだけに一致する
pattern = '^(?P<version>(?P<gcc>\d+\.\d+\.\d+)(?P<threads>posix|mcf)-(?P<llvm>\d+\.\d+\.\d+)-(?P<mingw>\d+\.\d+\.\d+)-(?P<crt>ucrt|msvcrt)-r(?P<rev>\d+))$'

[install]
url = "https://github.com/brechtsanders/winlibs_mingw/releases/download/{tag}/winlibs-x86_64-{threads}-seh-gcc-{gcc}-llvm-{llvm}-mingw-w64{crt}-{mingw}-r{rev}.zip"

[install.checksum]
url = "https://github.com/brechtsanders/winlibs_mingw/releases/download/{tag}/winlibs-x86_64-{threads}-seh-gcc-{gcc}-llvm-{llvm}-mingw-w64{crt}-{mingw}-r{rev}.zip.sha256"

[env]
LIBCLANG_PATH = "{install_dir}/bin"

[notes]
en = """
Keep winlibs-llvm set for the whole PC (the default of "anyver use"): anyver use winlibs-llvm {version}
Do not set winlibs at the same time. If it is set, remove it: anyver unuse winlibs
Run builds that use libclang (bindgen) with: anyver exec -- cargo build"""
ja = """
winlibs-llvm は、PC 全体に設定しておいてください（anyver use の既定）: anyver use winlibs-llvm {version}
winlibs と同時には設定しません。設定してある場合は、外してください: anyver unuse winlibs
libclang を使うビルド（bindgen など）は、次の形で実行します: anyver exec -- cargo build"""
```

- **`winlibs` と `winlibs-llvm` は、どちらか一方だけを設定します。** 両方が、`gcc` などの同じ名前のコマンドを持つためです。両方にバージョンを設定した場所では、`gcc` などは、ツール名の辞書順で先になる `winlibs` のものが使われ、`clang` などは `winlibs-llvm` のものが使われます（[05-shim.md](05-shim.md) の 10 節）。`anyver doctor` の D-14 が、この状態を知らせます。`winlibs` から切り替えるときは、`anyver unuse winlibs` の後に、`anyver use winlibs-llvm` を実行します。両方をインストールしておくことは、かまいません。
- **`winlibs` の節に書いたことは、`winlibs-llvm` にも当てはまります。** PC 全体に設定しておくこと、Rust と Go の動き、GCC の文字化けの扱い、ビルドした実行ファイルの DLL の注意です。
- **この配布物の Clang は、GCC の標準ライブラリを使うように作られています**（確認済み [290][293]）。`clang++` でのリンクに、同梱の GNU のリンカー（`ld`）が使われ、できた実行ファイルが `libstdc++-6.dll` を使っていた、という報告があります（確認済み [292]。GCC 14.2.0 と LLVM 18.1.8 の配布物）。Visual Studio Build Tools は、不要な見込みです（推定）。既定のターゲットの名前は、配布元の文書では確認できませんでした。`clang --version` の表示と、小さなプログラムのビルドで確かめます（要検証（V-50））。
- Clang は、MinGW のヘッダーとライブラリを、`--sysroot` の指定、自分の置き場所の隣、PATH で見つけた `x86_64-w64-mingw32-gcc` の 2 つ上のフォルダー、の順に探します（確認済み [257]）。shim は、インストール先にある本物の `clang.exe` を起動するので、自分の隣にある MinGW が見つかる見込みです（推定。要検証（V-50））。
- **libclang を使うビルド（Rust の bindgen など）は、`anyver exec -- cargo build` で実行します。** `LIBCLANG_PATH` は、shim 経由では、`winlibs-llvm` 自身のコマンドにしか渡りません。また、この配布物の `libclang.dll` は約 680 KB で、本体は、同じ `bin` フォルダーにある多数の DLL に分かれています（確認済み [246]）。shim だけで実行した場合は、`bin` フォルダーが PATH にないので、これらの DLL の読み込みに失敗する見込みです（推定）。`anyver exec` は、`LIBCLANG_PATH` を渡し、`bin` フォルダーを PATH に加えます（[13-tool-setup.md](13-tool-setup.md) の 5 節。要検証（V-50））。
- **LLVM を含む配布物は、毎回は公開されていません。** 調査時（2026-12-23）、posix・ucrt のタグで LLVM を含むものは、GCC 13.1.0〜14.2.0 の 11 件と、GCC 16.2.0 の r3 の 1 件でした。GCC 14.3.0、15.x、16.1.0 には、ありません（確認済み [289]）。配布元は、2025 年に公開を止め、2026-10-18 の `16.2.0` の r3 で再開しました。止めた理由は、新しい LLVM を GCC でビルドできなくなったことと、GCC と LLVM を 1 つにまとめることへの懸念です。今後も続けるという記載は、ありません（確認済み [291]）。そのため、`winlibs-llvm` の最新版の GCC が、`winlibs` の最新版より古い時期があり得ます。
- 配布物は、zip で約 420 MB です（`winlibs` は約 280 MB）。`bin` には、576 個のファイル（実行ファイル 238 個、DLL 325 個）があります（`16.2.0posix-23.1.3-14.0.0-ucrt-r3` の zip の一覧で確認 [246]）。
- `clangd`、`clang-format`、`clang-tidy`、`lldb` も shim になります。VS Code の拡張機能から使う場合の動きは、要検証（V-50）です。
- バージョンを省略した場合の選ばれ方は、`winlibs` と同じです（最も新しい GCC の、posix・ucrt のもの）。`anyver use winlibs-llvm 16.2.0` のように、GCC のバージョンだけでも指定できます。
- Linux では、対象外です。Clang が必要な場合は、OS のパッケージを使います（`apt install clang` など）。

### `pnpm`

| 項目 | 内容 |
|---|---|
| 対象 | pnpm 12 以降（ネイティブの実行ファイル）。 |
| バージョン一覧 | `https://github.com/pnpm/pnpm` のタグ（`v<バージョン>`）。 |
| 対象のバージョン | 12.0.0 以降（`min_version = "12.0.0"`）。 |
| URL | `https://github.com/pnpm/pnpm/releases/download/v{version}/{asset}`（`pnpm-win32-x64.zip`、`pnpm-linux-x64.tar.gz`）。 |
| 検証 | チェックサムのファイルがないので、GitHub の API が返すダイジェストを使います（`source = "github"`）。 |
| 展開 | 先頭フォルダーはありません。直下に、実行ファイル（Windows は `pnpm.exe`、Linux は `pnpm`）と、`dist` フォルダーがあります。Linux では実行権限を保ちます。 |
| 実行ファイル | `.` |
| 共有フォルダー | `{data_dir}/bin`（`pnpm add -g` で入れたコマンド） |
| `launch` のコマンド | `pn`、`pnpx`、`pnx`。`pnpm` の実行ファイルを起動します。`pnpx` と `pnx` は、`dlx` を前に付けます。 |
| 環境変数 | `PNPM_HOME={data_dir}`、`PNPM_CONFIG_CACHE_DIR={cache_dir}`、`PNPM_CONFIG_STATE_DIR={data_dir}/state`、`PNPM_CONFIG_UPDATE_NOTIFIER=false` |
| 自動 reshim | 有効 |
| おすすめのバージョン | 指定しません（最新のバージョンが入ります）。 |

同梱のマニフェストの全文は、次のとおりです。

```toml
schema = 1
name = "pnpm"
display_name = "pnpm"
description = "Package manager for Node.js"
homepage = "https://pnpm.io/"

[platforms.windows-x64]
vars = { asset = "pnpm-win32-x64.zip" }

[platforms.windows-x64.bins.launch]
pn = ["{install_dir}/pnpm.exe"]
pnpx = ["{install_dir}/pnpm.exe", "dlx"]
pnx = ["{install_dir}/pnpm.exe", "dlx"]

[platforms.linux-x64]
vars = { asset = "pnpm-linux-x64.tar.gz" }

[platforms.linux-x64.bins.launch]
pn = ["{install_dir}/pnpm"]
pnpx = ["{install_dir}/pnpm", "dlx"]
pnx = ["{install_dir}/pnpm", "dlx"]

[versions]
type = "git-tags"
repo = "https://github.com/pnpm/pnpm"
pattern = '^v(?P<version>\d+\.\d+\.\d+)$'
min_version = "12.0.0"

[install]
type = "archive"
url = "https://github.com/pnpm/pnpm/releases/download/v{version}/{asset}"

[install.checksum]
algorithm = "sha256"
source = "github"
repo = "pnpm/pnpm"
tag = "v{version}"
asset = "{asset}"

[bins]
dirs = ["."]
shared_dirs = ["{data_dir}/bin"]
auto_reshim = true

[env]
PNPM_HOME = "{data_dir}"
PNPM_CONFIG_CACHE_DIR = "{cache_dir}"
PNPM_CONFIG_STATE_DIR = "{data_dir}/state"
PNPM_CONFIG_UPDATE_NOTIFIER = "false"   # 通知が案内する pnpm self-update は、anyver では使わない
```

#### 配布物

- **pnpm は、12 から、ネイティブの実行ファイルになりました。** Node.js がなくても動きます（確認済み [299][300]）。調査時の最新は 12.30.1 です（確認済み [298]）。
- 配布物は、GitHub のリリースにあります。展開した直下に、実行ファイルと、`dist` フォルダー（ネイティブ拡張のビルドに使う node-gyp）があります。実行ファイルは、隣に `dist` があることを前提にしています（確認済み [301]。調査では、中身の一覧だけを確かめました。展開して動かすことは、要検証（V-56））。
- **11 以前は、対象外です。** 11 は、Node.js を埋め込んだ実行ファイルで、配布物の形が、12 と違います。10 以前は、配布物の形に加えて、設定の読み方（環境変数の名前）も違います（確認済み [301][302]）。同梱のマニフェストでは、`min_version = "12.0.0"` で、一覧から除きます。11 以前の pnpm を指定しているプロジェクトでは、pnpm 12 が、指定された版を自分で取得して実行します（「pnpm 自身による切り替え」）。
- 同じリポジトリには、別の製品のタグ（`pnpr@...`）と、プレリリースのタグ（`v12.0.0-rc.1` など）もあります。`pattern` は、`v` に 3 つ組の数字が続くタグだけを採用するので、これらは一覧に入りません（確認済み [301]）。
- **`pn`、`pnpx`、`pnx` は、別名です。** 配布物には含まれません。`launch` で定義します。`pn` は `pnpm` と同じ、`pnpx` と `pnx` は `pnpm dlx` と同じです（確認済み [299]）。`anyver exec` と `anyver env` の下では、別名ではなく、`pnpm` と `pnpm dlx` を使います。別名は、shims フォルダーで見つかるので、corepack が共有フォルダーに置いた `pnpx` があると、そちらが先に見つかるためです（[04-cli.md](04-cli.md) の `exec`）。
- pnpm が実行するスクリプトの中の `node` は、shim を通ります。Node.js のバージョンは、そのフォルダーの `node` の設定で決まります（[12-ecosystem.md](12-ecosystem.md) の 2 節の R2）。pnpm 自体は Node.js を必要としないので、マニフェストの `requires` には、`node` を書きません。

#### 置き場

**pnpm のデータは、ルート内に置きます**（DEC-72）。anyver のフォルダーを削除すると、一緒に消えます。例外は、2 つあります。ルートと別のドライブにあるプロジェクトのストアと、プロジェクトの指定で 10 以前の pnpm に切り替わった場合の、キャッシュと状態です。

| データ | 場所 | 向け方 |
|---|---|---|
| ストア（パッケージの実体） | ルートと同じドライブのプロジェクトは `<ルート>/data/pnpm/store`。別のドライブのプロジェクトは、そのドライブの直下の `.pnpm-store` | `PNPM_HOME`（場所は pnpm が決めます） |
| `pnpm add -g` で入れたパッケージと、そのコマンド | `<ルート>/data/pnpm/global`、`<ルート>/data/pnpm/bin` | `PNPM_HOME` |
| pnpm が切り替えのために取得した、別の版の pnpm | ストアの中（`links`） | `PNPM_HOME` |
| pnpm が、プロジェクトの指定（`devEngines.runtime`）で取得した Node.js | ストアの中（`links`） | `PNPM_HOME` |
| キャッシュ（パッケージの情報、`pnpm dlx` の作業用） | `<ルート>/cache/pnpm` | `PNPM_CONFIG_CACHE_DIR` |
| 状態（更新の確認の記録など） | `<ルート>/data/pnpm/state` | `PNPM_CONFIG_STATE_DIR` |
| 設定ファイル（`pnpm config set -g`、`pnpm login` が書くもの） | pnpm の既定の場所（Windows は `%LOCALAPPDATA%\pnpm\config`、Linux は `~/.config/pnpm`） | 移しません |

- 既定の場所と、環境変数の名前は、pnpm 12.30.1 のソースと説明書で確認しました（確認済み [299][300]）。キャッシュと状態は、`PNPM_HOME` では動かないので、別の変数で向けます。anyver の下で、表のとおりになることは、要検証（V-56）です。
- **ストアの場所は、固定しません**（依頼者の決定。DEC-72）。pnpm は、プロジェクトの `node_modules` の中のファイルを、ストアのファイルへのハードリンクとして作ります。ハードリンクは、同じドライブ（ボリューム）の中でしか作れません（確認済み [37]。実機で確認）。pnpm は、プロジェクトから `PNPM_HOME` の下へハードリンクを作れるかを試し、作れる場合はそこのストアを、作れない場合は、プロジェクトのあるドライブの直下の `.pnpm-store`（例: `D:\.pnpm-store`）を使います（確認済み [299][300]）。
- **プロジェクトが 10 以前の pnpm を指定している場合は、キャッシュと状態が、ルートの外に作られます。** pnpm 12 は、指定された版に切り替わります（「pnpm 自身による切り替え」）。10 以前の pnpm は、`PNPM_HOME` は読みますが、`PNPM_CONFIG_` で始まる変数を読みません（確認済み [302]）。ストアは、ルート内（別のドライブでは `.pnpm-store`）のままです。キャッシュと状態は、pnpm の既定の場所（Windows は、`%LOCALAPPDATA%` の `pnpm-cache` と `pnpm-state`）に作られます。更新の通知も、止まりません。10 以前が読む、`npm_config_` で始まる変数は、npm が警告を表示するので、設定しません（7 節。DEC-72。anyver の下での動きは、要検証（V-58））。
- 別のドライブの `.pnpm-store` は、ルートを削除しても残ります（7 節）。ルートを、プロジェクトと同じドライブに置けば、ストアはルート内に入ります。
- ストアを削除しても、プロジェクトの `node_modules` の中のファイルは、そのまま使えます。ハードリンクは、どちらか一方が残っていれば、内容が残るためです。
- ストアを必ずルート内に置きたい場合は、`config.toml` で `PNPM_CONFIG_STORE_DIR` を指定します。別のドライブのプロジェクトでは、ハードリンクの代わりにコピーになり、インストールが遅くなり、ディスクを多く使います（確認済み [300]。[13-tool-setup.md](13-tool-setup.md) の 6.7 節）。
- **ハードリンクとジャンクションを作るのに、管理者権限も、開発者モードも要りません**（確認済み [37]。実機で確認: 管理者でなく、開発者モードが無効の状態で、どちらも作れました。シンボリックリンクは、作れませんでした）。pnpm は、Windows でシンボリックリンクを作れない場合、ジャンクションを使います（確認済み [300]）。FAT32 や exFAT のドライブでは、ハードリンクを作れません。pnpm は、コピーに切り替えます。
- 設定ファイルは、`~/.npmrc` と同じ扱いにします。ほかの方法で入れた pnpm と共有したままにし、anyver は触れません。
- pnpm は、ロック用のフォルダーと一時ファイルを、ルートの外（Windows は `%LOCALAPPDATA%` と `%TEMP%`、Linux は `/tmp` など）にも作ります（確認済み [299][300]。7 節）。

#### pnpm 自身による切り替え

- **プロジェクトが指定する pnpm の版への切り替えは、止めません**（DEC-73）。pnpm 12 は、`package.json` の `packageManager`（または `devEngines.packageManager`）に、自分と違う版が書かれていると、その版を取得して、そちらを実行します（既定の動き。設定は `pmOnFail`。確認済み [299][300]）。取得したものは、ストアの中に入ります。
- anyver が決めるのは、最初に起動する pnpm です。実際に動く版は、プロジェクトの指定で決まります。Go（自動の切り替えを止めます）や Rust（anyver の設定が、`rust-toolchain.toml` より優先されます）とは、扱いが違います。`packageManager` は、プロジェクトが `package.json` に明示した指定です。違う版で動かすと、ロックファイルの形式が合わないことがあります（推定）。プロジェクトの中では、`pnpm --version` が、指定された版を表示します。`anyver current` の表示と違っても、異常ではありません。
- 11 以前の版が指定されている場合、pnpm 12 は、その版の実行ファイル（npm のパッケージ `@pnpm/exe`）を取得して実行します（Windows x64 と、glibc の Linux x64 の場合。確認済み [299]）。この実行ファイルは、Node.js を埋め込んでいる見込みです（10 と 11 の配布物の説明からの推定）。
- `packageManager` に yarn や npm が書かれたプロジェクトで pnpm を実行すると、pnpm がエラーにします（確認済み [299]）。
- 切り替えを止めたい場合は、`config.toml` で `PNPM_CONFIG_PM_ON_FAIL` を指定します（[13-tool-setup.md](13-tool-setup.md) の 6.7 節）。
- **pnpm が Node.js を入れる機能も、止めません**（DEC-73）。プロジェクトが `package.json` の `devEngines.runtime` で Node.js を指定していると、`pnpm install` が、その Node.js を取得して、スクリプトの実行に使います（確認済み [300]）。この場合、pnpm が実行するスクリプトの中の `node` は、anyver が選んだものではありません（[12-ecosystem.md](12-ecosystem.md) の 7.2 節）。
- `pnpm runtime set`（以前の `pnpm env`）は、使いません。Node.js のバージョンは、`anyver use node <バージョン>` で決めます（[12-ecosystem.md](12-ecosystem.md) の 3.7 節）。

#### 使わないコマンド

- **`pnpm self-update` は、使いません。** pnpm の更新は、`anyver use pnpm <バージョン>` で行います。`pnpm self-update` は、新しい pnpm を、`PNPM_HOME` の下に入れます（確認済み [225][299]）。共有フォルダーに `pnpm` という名前のコマンドができますが、使われるのは、ツール本体の `pnpm` です（[05-shim.md](05-shim.md) の 10 節。`anyver doctor` の D-24）。実行した場合にできるものと、その取り除き方は、要検証（V-59）です。
- **pnpm の更新の通知は、止めます**（`PNPM_CONFIG_UPDATE_NOTIFIER=false`）。通知は、`pnpm self-update` を実行するよう案内するためです（確認済み [299]）。新しいバージョンは、`anyver list pnpm --remote` で確かめます。npm の通知を止めないのは、npm の案内するコマンドが、anyver の下でそのまま正しく働くためです（`node` の節）。
- **`pnpm setup` は、実行しないでください。** shim は、`PNPM_HOME` を、ルート内のフォルダーに上書きします。その状態で `pnpm setup` を実行すると、ルート内のフォルダー（`<ルート>\data\pnpm`）が、ユーザー環境変数の `PNPM_HOME` に登録され、その下の `bin` が、ユーザー PATH の先頭に加わる見込みです（pnpm の動きは、確認済み [224][299]。anyver での結果は、要検証（V-59））。その後の `pnpm` は、shim を通らなくなります。ルートを削除した後も、ユーザー環境変数と PATH の項目が残ります。`pnpm add -g` のエラーが `pnpm setup` を案内しますが、従わないでください。実行してしまった場合の戻し方は、[12-ecosystem.md](12-ecosystem.md) の 3.7 節にあります。`anyver doctor` の D-20 が、`PNPM_HOME` があることを知らせます。
- **`pnpm add -g` は、shim 経由では失敗します。** pnpm は、グローバルに入れたコマンドの置き場（`PNPM_HOME` の下の `bin`）が PATH にあることを確かめ、なければエラーにします（`ERR_PNPM_GLOBAL_BIN_DIR_NOT_IN_PATH`。置き場を明示しても、検査は行われます。確認済み [299]）。shim は、子プロセスの PATH を変えません（DEC-30）。`anyver exec -- pnpm add -g <パッケージ>` で実行します。`exec` の下では、共有フォルダーが PATH に入ります（[04-cli.md](04-cli.md) の `exec`）。入れたコマンドは、`exec` の終了時に、shim になります（[04-cli.md](04-cli.md) の `exec` の「実行の後」。要検証（V-58））。`pnpm remove -g` や `pnpm update -g` のように、グローバルのパッケージを扱うほかのコマンドも、同じように、`anyver exec` を介して実行します（検査の対象になるコマンドの範囲は、要検証（V-58））。コマンドを入れるだけなら、`npm install -g` も使えます。
- 扱いの一覧は、[12-ecosystem.md](12-ecosystem.md) の 3.7 節にあります。anyver 以外の方法で入れた pnpm がある場合の動きは、同資料の 3.8 節にあります。

## 6. フェーズ 5 のツール

### `dart`

| 項目 | 内容 |
|---|---|
| バージョン一覧 | `https://storage.googleapis.com/storage/v1/b/dart-archive/o?prefix=channels/stable/release/&delimiter=/`。`prefixes` が文字列の配列で、`channels/stable/release/3.14.4/` の形からバージョンを取り出します。数字だけの古い項目と `latest/` は正規表現で除きます。 |
| URL | `https://storage.googleapis.com/dart-archive/channels/stable/release/{version}/sdk/dartsdk-{os}-x64-release.zip`（`windows`、`linux`）。 |
| 検証 | URL に `.sha256sum` を付けたファイル（`sums` 形式）。 |
| 展開 | 先頭フォルダー `dart-sdk/` を取り除きます。 |
| 実行ファイル | `bin` |
| 共有フォルダー | `{data_dir}/pub-cache/bin`（`dart pub global activate` で入れたコマンド。全バージョンで共有） |
| 環境変数 | `PUB_CACHE={data_dir}/pub-cache` |
| 自動 reshim | 有効 |

`flutter` も `dart` コマンドを含みます。両方にバージョンを設定した場合、ツール名の辞書順で先になる `dart` のものが使われます。

- Dart の SDK には、自分自身を更新するコマンドがありません。
- Dart 3.10 からは、`dart pub global activate` の後継として `dart install` があります。実行ファイルは、`DART_DATA_HOME` の下に入ります（既定は、Windows が `%LOCALAPPDATA%\Dart\install\bin`）。同梱のマニフェストでは、`DART_DATA_HOME` を設定しません。`dart install` で入れた実行ファイルは、ルートの外に入り、shim になりません。shim にしたいコマンドは、`dart pub global activate` で入れます。`DART_DATA_HOME` をルート内に向けて、その `install/bin` を共有フォルダーに加えられるかどうかは、要検証（V-45）です。

### `flutter`

| 項目 | 内容 |
|---|---|
| バージョン一覧 | `https://storage.googleapis.com/flutter_infra_release/releases/releases_{os}.json`（`windows`、`linux`）。`releases[]` のうち `channel` が `stable` の要素から、`version`、`archive`、`sha256` を取り出します。 |
| URL | `https://storage.googleapis.com/flutter_infra_release/releases/{archive}` |
| 検証 | 一覧の `sha256`。 |
| 展開 | Windows は zip、Linux は tar.xz。先頭フォルダー `flutter/` を取り除きます。 |
| 実行ファイル | `bin`（Windows は `flutter.bat`、`dart.bat`） |
| 共有フォルダー | `{data_dir}/pub-cache/bin`（`flutter pub global activate` で入れたコマンド。全バージョンで共有） |
| 環境変数 | `PUB_CACHE={data_dir}/pub-cache` |
| パスの制限 | `plain_path = true`（配布元が、空白と特殊文字を含まない場所に置くよう指定しています） |
| 自動 reshim | 有効 |
| 案内 | Git が必要なこと。Windows では、プラグインを使う場合に開発者モードが必要なこと。 |

他のツールと異なる点があります。

- **pub のキャッシュは、`dart` とは別の場所に置きます**（`<ルート>/data/flutter/pub-cache`）。データフォルダーは、ツールごとに分かれています。`anyver uninstall flutter --all` が、`dart` のデータを消さないようにするためです。`flutter pub global activate` で入れたコマンドは、`flutter` の共有フォルダーに入り、shim になります。`dart` と `flutter` の両方にバージョンを設定した場所では、`dart` コマンドは `dart` のものが使われるので、`dart pub global activate` の行き先は、`dart` の置き場です。`anyver exec` と `anyver env` の下では、`PUB_CACHE` は、ツール名の辞書順で先になる `dart` の値です（[04-cli.md](04-cli.md) の `exec`）。これらの動きは、要検証（V-53）です。入れたコマンドが shim になることの試験は、[12-ecosystem.md](12-ecosystem.md) の PK-28 です。
- **配布物が非常に大きい**（Windows の zip で約 1.9 GB、2 万個以上のファイル）。展開に時間がかかり、パスも長くなります。
- **Git が必要です。** 配布物は Git の作業フォルダーになっており、Flutter は実行時に git コマンドを使います。anyver は Git を用意しません。
- **インストール先に自分で書き込みます。** 実行時に追加のファイルを `bin/cache` にダウンロードします。`flutter upgrade` や `flutter channel` を実行すると、フォルダーの中身が別のバージョンに変わり、anyver の記録と食い違います。これらのコマンドは使わず、`anyver use flutter <バージョン>` で切り替えるよう説明書に書きます。`flutter downgrade` も同じです。実行してしまった場合は、`anyver uninstall flutter <バージョン>` でそのバージョンを削除して、入れ直します（[12-ecosystem.md](12-ecosystem.md) の 3.7 節）。
- **Flutter は、新しいバージョンがあると、`flutter upgrade` を実行するよう案内する通知を表示します。** anyver では、この案内に従いません。通知は、オプション `--no-version-check` を付けると表示されません（設定として保存する方法は、調査では見つかりませんでした）。同梱のマニフェストでは、通知を止めません。Flutter の本物は `flutter.bat` で、`launch` の先頭にはバッチファイルを書けないためです（[07-manifest.md](07-manifest.md) の 4.6 節）。ほかの方法で止められるかどうかは、要検証（V-45）です。
- **ルートのパスに空白を含められません。** マニフェストで `plain_path = true` を指定します。
- Linux でデスクトップ向けにビルドするには、OS のパッケージ（clang、cmake、GTK の開発用ファイルなど）が別途必要です。Windows 向けには、Visual Studio Build Tools（「C++ によるデスクトップ開発」のワークロード）が必要です。
- **Windows でプラグインを含むプロジェクトをビルドするには、開発者モードが必要です。** Flutter がシンボリックリンクを作るためです。anyver 自体は、開発者モードを必要としません。
- **Android SDK と JDK の場所は、Flutter に教える必要があります。** Flutter は、PATH 上の `adb` の場所から SDK を推測しますが、shim では働きません。`flutter config --android-sdk` と `flutter config --jdk-dir` で指定するか、`anyver exec -- flutter ...` で実行します（[13-tool-setup.md](13-tool-setup.md) の 4.12 節。要検証（V-36））。

案内の文面は、次のとおりです。基本の `[notes]` は Linux で使い、Windows では `[platforms.windows-x64.notes]` を使います。

```toml
[notes]
en = "Flutter needs Git on PATH. anyver does not install Git."
ja = "Flutter は Git を使います。Git は、anyver では入りません。別に入れてください。"

[platforms.windows-x64.notes]
en = """
Flutter needs Git for Windows on PATH. anyver does not install Git.
Building projects that use plugins needs Windows Developer Mode."""
ja = """
Flutter は Git for Windows を使います。Git は、anyver では入りません。別に入れてください。
プラグインを使うプロジェクトのビルドには、Windows の開発者モードが必要です。"""
```

### `android-sdk`

| 項目 | 内容 |
|---|---|
| バージョン一覧 | 内蔵処理 `android-sdk`。 |
| URL | `https://dl.google.com/android/repository/commandlinetools-{os}-{build}_latest.zip`（`win`、`linux`）。 |
| 検証 | 内蔵処理が返す `{sha1}`（SHA-1。`source = "value"`）。配布元は、SHA-1 しか提供していません。 |
| 展開 | zip。先頭フォルダー `cmdline-tools/` を残して展開し、展開後の手順で、中身を `cmdline-tools/latest/` へ移します（下のマニフェスト）。 |
| 実行ファイル | `cmdline-tools/latest/bin`、`platform-tools`、`emulator` |
| 環境変数 | `ANDROID_HOME={install_dir}`、`ANDROID_USER_HOME={data_dir}/user`。取り除くもの: `JAVA_HOME`、`ANDROID_SDK_ROOT` |
| 依存 | `java` |
| 自動 reshim | 有効 |
| パスの制限 | `plain_path = true` |
| 案内 | ライセンスへの同意の方法。Gradle のラッパーや Flutter から使うときの方法。 |

内蔵処理 `android-sdk` の働き:

1. `https://dl.google.com/android/repository/repository2-3.xml` を取得します。
2. `path` が `cmdline-tools;<バージョン>` で、安定版のチャネルに属するパッケージを探します。
3. 現在の OS 向けの配布物について、バージョン、URL に含まれるビルド番号（`{build}`）、チェックサム（`{sha1}`）を返します。OS と配布物の対応は、内蔵処理が持ちます。

マニフェストの全文は、次のとおりです。

```toml
schema = 1
name = "android-sdk"
display_name = "Android SDK Command-line Tools"
description = "Android SDK command-line tools (sdkmanager)"
homepage = "https://developer.android.com/tools/sdkmanager"
requires = ["java"]
plain_path = true

[platforms.windows-x64]
vars = { os = "win" }

[platforms.linux-x64]
vars = { os = "linux" }

[versions]
type = "builtin"
handler = "android-sdk"

[install]
type = "archive"
# strip_components は書かない（先頭フォルダー cmdline-tools/ を残して展開する）
url = "https://dl.google.com/android/repository/commandlinetools-{os}-{build}_latest.zip"

[install.checksum]
algorithm = "sha1"
source = "value"
value = "{sha1}"

# 展開した cmdline-tools/ を、cmdline-tools/latest/ へ移す（3 つの手順）
[[install.post]]
move = { from = "cmdline-tools", to = "cmdline-tools-tmp" }

[[install.post]]
mkdir = ["cmdline-tools"]

[[install.post]]
move = { from = "cmdline-tools-tmp", to = "cmdline-tools/latest" }

[bins]
dirs = ["cmdline-tools/latest/bin", "platform-tools", "emulator"]
auto_reshim = true

[env]
ANDROID_HOME = "{install_dir}"
ANDROID_USER_HOME = "{data_dir}/user"
# 親から受け取った値が残っていると、別の場所を使ってしまう変数を取り除く
JAVA_HOME = ""
ANDROID_SDK_ROOT = ""

[notes]
en = """
Accept the SDK licenses first: sdkmanager --licenses
Gradle and Flutter do not get ANDROID_HOME through shims. Run them with "anyver exec -- ./gradlew ..." or set sdk.dir in local.properties."""
ja = """
最初に、SDK のライセンスに同意してください: sdkmanager --licenses
Gradle のラッパーや Flutter には、shim 経由では ANDROID_HOME が渡りません。anyver exec -- ./gradlew ... で実行するか、local.properties に sdk.dir を書きます。"""
```

- 展開後の手順は、`move`（名前の変更）と `mkdir` だけで書きます。`move` にはワイルドカードがないので、先頭フォルダーを残して展開し、フォルダーごと移します。
- `dirs` の `platform-tools` と `emulator` は、インストールの直後にはありません。利用者が `sdkmanager` でパッケージを入れた後に作られます。
- **`JAVA_HOME` を取り除きます。** shim は、依存するツール（`java`）の環境変数を設定しません。親プロセスに別の JDK を指す `JAVA_HOME` が残っていると、SDK のコマンド（`sdkmanager` など）が、そちらを使うおそれがあります。取り除いて、PATH 上の `java`（shim）を使わせます。これにより、JDK のバージョンは、そのフォルダーの `java` の設定で決まります。起動用のスクリプトが、`JAVA_HOME` がなければ PATH の `java` を使うことは、要検証（V-54）です。`anyver exec` と `anyver env` の下では、`java` も対象であれば、`java` が設定する `JAVA_HOME` が使われます。値を設定する指定が、取り除く指定に優先するためです（[04-cli.md](04-cli.md) の `exec`。DEC-68）。
- **1 つのバージョンが、1 つの独立した SDK のフォルダーになります。** コマンドラインツールは、SDK のフォルダーの中の決まった場所（`cmdline-tools/latest`）に置く必要があります。そのため、インストール先そのものを SDK のフォルダーとします。
- プラットフォームやビルドツールなどの SDK のパッケージは、利用者が `sdkmanager` で入れます。入れたものは、そのバージョンのインストール先に入ります。コマンドラインツールのバージョンを変えると、SDK のパッケージは入れ直しになります。
- `platform-tools` などのフォルダーは、パッケージを入れた後に作られます。自動 reshim で shim に反映されます。
- 配布元は、`sdkmanager` を非推奨とし、新しいコマンドへの移行を案内しています（調査時に公式の文書で確認）。現行の配布物の構成と、後継のコマンドの扱いは、要検証（V-17）です。
- `sdkmanager --update` は、導入済みのパッケージをすべて更新します。コマンドラインツール自身（`cmdline-tools/latest`）が更新の対象になる場合、anyver が記録しているバージョンと、実際の中身が食い違います。対象になるかどうかは、調査では確認できませんでした（要検証（V-17））。説明書では、パッケージ名を指定して更新するよう案内します。
- マニフェストで `plain_path = true` を指定します（空白を含む場所は、Flutter が未対応と表示し、NDK がエラーにします）。
- **Gradle でのビルドには、SDK の場所を別に教える必要があります。** anyver は、Gradle を扱いません（8.1 節）。Android のプロジェクトは、Gradle のラッパー（`gradlew`）でビルドします。ラッパーは shim を通らないので、`ANDROID_HOME` は設定されません。プロジェクトの `local.properties` に `sdk.dir` を書くか、`anyver exec -- ./gradlew ...` で実行します。ライセンスへの同意（`sdkmanager --licenses`）と、エミュレーターに必要な OS の機能を含め、[13-tool-setup.md](13-tool-setup.md) の 4.13 節にまとめます。Gradle のラッパーでのビルドは、要検証（V-36）です。

## 7. 既知の残留

環境変数で置き場を変えられず、ルートの外に作られるものです。`anyver self uninstall --purge`（`uninstall.cmd`）の後も、`anyver uninstall <ツール> --all` の後も残ります。説明書に一覧を載せます。`self uninstall` は、確認の表示の中で、残るものがあることを知らせます（[06-shell-integration.md](06-shell-integration.md) の 6 節）。

| ツール | 残るもの |
|---|---|
| `go` | 利用状況の記録（ユーザーの設定フォルダーの `go/telemetry`）。`go install golang.org/dl/...` で別の Go を入れた場合の `%USERPROFILE%\sdk`（anyver では使いません） |
| `node` | `~/.npmrc`（利用者が作った場合。共有のため意図的に移していません）。yarn 1.x を使った場合のキャッシュ（Windows は `%LOCALAPPDATA%\Yarn\Cache`、Linux は `~/.cache/yarn`。依頼者の決定で、移していません。DEC-72）。`npm install -g pnpm` や corepack で入れた pnpm を使った場合の、pnpm の置き場（既定は、Windows が `%LOCALAPPDATA%` の `pnpm`、`pnpm-cache`、`pnpm-state`。ツール `pnpm` を使えば、ルート内に入ります） |
| `pnpm` | ルートと別のドライブにあるプロジェクトのストア（そのドライブの直下の `.pnpm-store`。依頼者の決定で、場所を固定していません。DEC-72）。プロジェクトの指定で、10 以前の pnpm に切り替わった場合の、キャッシュと状態（Windows は、`%LOCALAPPDATA%` の `pnpm-cache` と `pnpm-state`）。設定ファイル（利用者が `pnpm config set -g` や `pnpm login` で作った場合。共有のため意図的に移していません）。ロック用のフォルダー（Windows は `%LOCALAPPDATA%` の下の、`pnpm-` で始まる名前のフォルダー。Linux は `/tmp` など）と、一時ファイル |
| `python` | 対話モードの履歴ファイル、pip の設定ファイル（利用者が作った場合）、仮想環境の中で実行した pip のキャッシュ（shim を通らないので、既定の場所に作られます） |
| `java` | ユーザーフォルダーの `.java` など、アプリケーションが作る設定 |
| `dotnet` | NuGet の設定ファイル（ユーザーの設定フォルダー） |
| `rust` | `rustup self update` を実行した場合の、レジストリのアンインストール用のキーの値（anyver は、rustup の自己更新を無効にしているので、通常は作られません） |
| Gradle のラッパー（Android、Flutter、Java のプロジェクト） | `~/.gradle`（ラッパーがダウンロードした Gradle と、依存ライブラリのキャッシュ。anyver は Gradle を扱わないので、置き場を変えません） |
| `dart`、`flutter` | ツールの設定と利用状況の記録（ユーザーの設定フォルダー。Flutter は、Windows では `%APPDATA%\.flutter_settings` と `%APPDATA%\.flutter_tool_state`）。`dart install` で入れた実行ファイル（同梱のマニフェストは、`DART_DATA_HOME` を設定しません。要検証（V-45）） |
| 単体のコマンド（8.2 節） | それぞれのコマンドの既定の置き場（uv のキャッシュとデータ、Bazelisk がダウンロードした Bazel など）。anyver は、これらの置き場を変えません |

この表の内容は、各ツールを実装するフェーズで、実際の動作で確かめて更新します（要検証（V-18））。

## 8. 同梱しないツール

同梱するツールの範囲は、2 節のとおりです（DEC-59、DEC-62、DEC-71）。この節には、対象から外したツールと代わりの方法、単体のコマンドの入れ方、追加の候補をまとめます。

### 8.1 対象から外したツール

前身ツールが扱っていた 17 種類のうち、次の 5 つは、同梱しません。残りの 12 個に、`winlibs-llvm` と `pnpm` を加えた 14 個が、同梱するツールです。決定の理由と経緯は、[11-decisions.md](11-decisions.md) の DEC-59、DEC-62、DEC-71 にあります。

| ツール | 同梱しない理由 | 代わりの方法 |
|---|---|---|
| Bazel | プロジェクトごとのバージョンの切り替えは、Bazelisk が行います。Windows では、前提のソフトウェア（Visual C++ の再頒布可能パッケージ、MSYS2 など）が多くあります。 | Bazelisk を使います（8.2 節）。 |
| Gradle | Android、Flutter、Java のプロジェクトは、Gradle のラッパー（`gradlew`）を使います。ラッパーは、プロジェクトが指定する Gradle を、自分でダウンロードします。PATH 上の `gradle` のバージョンは、使われません。 | プロジェクトのラッパーを使います（[13-tool-setup.md](13-tool-setup.md) の 4.11 節）。新しいプロジェクトのラッパーは、`flutter create` や IDE が作ります。 |
| Kotlin のコンパイラー | Kotlin のプロジェクトでは、Gradle のプラグインがコンパイラーを取得します。単体のコンパイラー（`kotlinc`）を直接使う場面は、限られます。 | Gradle のラッパーでビルドします。 |
| MinGW-w64（mingw-builds） | `winlibs` と役割が同じで、同じ名前のコマンドを含みます。配布物は 7z 形式で、`archive` では展開できません。 | `winlibs` を使います。 |
| LLVM（公式の配布物） | Windows 向けの Clang が、既定で Microsoft のリンカーとライブラリを使います。Visual Studio Build Tools がないと、リンクできません（確認済み [182]）。 | Windows では、LLVM を含む WinLibs を使います（`winlibs-llvm` の節）。Linux では、OS のパッケージ（`apt install clang` など）を使います。 |

- 公式の LLVM を MinGW（`winlibs`）と組み合わせるには、shim だけでは足りず、`anyver exec` や `--sysroot` の指定が必要になる見込みです（推定）。配布物は大きく（Windows の tar.xz で約 900 MB）、ファイル名の形が、バージョンによって変わっています。
- 自分で使いたい場合は、利用者のマニフェストで追加できます（[07-manifest.md](07-manifest.md) の 2 節と 9 節）。Gradle と Kotlin のコンパイラーは zip 形式なので、`archive` で書けます。
- 公式の LLVM も、`archive` で書けます。一覧は、`https://github.com/llvm/llvm-project` のタグ（`llvmorg-<バージョン>`）です。配布物は、Windows x64 が 18.1.0 以降の `clang+llvm-{version}-x86_64-pc-windows-msvc.tar.xz`、Linux x64 が 19.1.0 以降の `LLVM-{version}-Linux-X64.tar.xz` です（それより古いものは、形が一定しません）。チェックサムのファイルがないので、`source = "github"` を使います。tar.xz の展開は、フェーズ 5 で実装します。
- `archive` が扱う形式は、zip、tar.gz、tar.xz です（[07-manifest.md](07-manifest.md) の 4.5 節）。次の配布物は、マニフェストでは書けません。
  - 実行ファイル 1 つだけの配布（Bazel）。
  - 7z 形式（mingw-builds）。
  - tar.zst 形式（公式の LLVM の 23.1 以降の配布物にある形式）。同じ配布物の tar.xz は、展開できます。

### 8.2 単体のコマンドの入れ方

タスクランナーやパッケージ管理ツールのような単体のコマンドは、`pnpm` を除いて、同梱しません。同梱するツールのパッケージ管理コマンドで入れます。入れたコマンドは、ルート内に入り、shim になります（[12-ecosystem.md](12-ecosystem.md) の 3 節）。

| コマンド | 入れ方 | 入る場所 |
|---|---|---|
| Task（go-task） | `npm install -g @go-task/cli`（配布元の公式のパッケージ）。または `go install github.com/go-task/task/v3/cmd/task@latest`（ソースからビルドします） | 共有フォルダー（全バージョンで共有） |
| uv | `pip install uv` | その Python のバージョンのインストール先（バージョンごとに入れます） |
| yarn | `npm install -g corepack`（プロジェクトが `packageManager` で版を指定している場合）。または `npm install -g yarn`（yarn 1.x だけ） | 共有フォルダー |
| Bazelisk | `npm install -g @bazel/bazelisk`。または `go install github.com/bazelbuild/bazelisk@latest` | 共有フォルダー |

コマンドごとの注意は、次のとおりです。

- **Task**: bash のない Windows でも動きます（シェルの解釈と、基本的なコマンドを内蔵しています）。Wails v3 は Task を内蔵しているので（`wails3 task`）、Wails のビルドだけなら、別に入れる必要はありません。
- **uv**: 既定では、キャッシュとデータをユーザーフォルダーに置きます。必要な Python が見つからないと、自分でダウンロードし、Windows ではレジストリに登録します。置き場と動きを変える設定例は、[13-tool-setup.md](13-tool-setup.md) の 6 節にあります。
- **yarn**: `corepack enable` は、要りません。yarn 2 以降のキャッシュは、ルート内に入ります。yarn 1.x のキャッシュは、ルートの外に残ります（`node` の節。[12-ecosystem.md](12-ecosystem.md) の 3.7 節）。
- **pnpm**: 単体のコマンドですが、同梱します（`pnpm` の節。DEC-71）。
- **Bazelisk**: ダウンロードした Bazel を、ユーザーフォルダーに置きます（`BAZELISK_HOME` で変えられます）。
- 確認したのは、各配布元の文書にある導入方法と、既定の置き場です（確認済み [242][247][248][252][253][254]）。**anyver の下で入れて動かすことは、要検証（V-46）です。**
- これらのコマンドが自分のデータを置く場所は、anyver が管理しません。ルートの外に作られたものは、`anyver self uninstall --purge` の後も残ります（7 節）。

### 8.3 追加の候補（言語と実行環境）

最初の正式版には含めません。正式版の後に、要望を見て決めます（DEC-59）。いずれも、既存の方式（`json` または `git-tags` と `archive`）で書ける見込みです（推定）。

| ツール | 一覧の入手元 | 備考 |
|---|---|---|
| Bun | GitHub のタグ（`bun-v<バージョン>`） | zip。`SHASUMS256.txt` あり。 |
| Deno | `https://deno.com/versions.json` | zip。 |
| Zig | `https://ziglang.org/download/index.json` | チェックサムが JSON に含まれる。 |
| Yarn 6 | `https://repo.yarnpkg.com` の一覧 | ネイティブの実行ファイル（zip）。調査時はリリース候補（確認済み [307]）。プロジェクトの `packageManager` に従って版を切り替える仕組み（Yarn Switch）を含む。正式版が出た後に、`pnpm` と同じ扱いにできるかを調べる。 |

Ruby と PHP は、候補に入れていません。Windows では、ネイティブ拡張のビルドや実行に、別のソフトウェアが必要になる見込みです（推定）。対応する場合は、[13-tool-setup.md](13-tool-setup.md) の観点で調べます。
