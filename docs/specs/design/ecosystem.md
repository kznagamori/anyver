# 実装仕様　同梱ツール・開発環境・説明書

[仕様書索引](../README.md) ／ [導入手順](install.md) ／ [実行環境](runtime.md)

## DS-35 ツール固有の準備

[ツール別定義第3〜6節](../../idea/08-tools.md)の URL・抽出条件・対応版・配置・除外名を DS-15 の入力にし、以下の差を反映する。I は `installs/T/V`、D は `data/T`、C は `cache/T`。OS の指定がないものは両 OS、両 WinLibs は Windows 限定。検証と展開の失敗は DS-17・18、実行後のコマンド増減は DS-26 に従う。

| T | 一覧・照合と導入後の処理 |
| --- | --- |
| go | go.dev の JSON から OS・CPU に合うアーカイブと SHA-256 を取得。先頭を除き bin を走査。GOPATH は D/gopath、GOCACHE は C/build、GOENV は D/env。GOROOT・GOBIN・GOMODCACHE を除き GOTOOLCHAIN=local。D/gopath/bin を共有する。 |
| node | dist/index.json の正式版・対象 files を選び SHASUMS256.txt で照合。最新 LTS 系列を推奨。先頭を除き DS-36 の起動指定を生成する。 |
| python | Windows は python.org の index-windows.json から PythonCore の通常 amd64 zip（3.11.0 以降）と hash.sha256 を選び、直下と Scripts を走査。Linux は pbs で python-build-standalone と同リリースの SHA256SUMS を使う。PIP_CACHE_DIR は C/pip、PYTHONUSERBASE は D/userbase、PYTHONHOME を削除。Windows は PYTHONIOENCODING=utf-8。 |
| java | adoptium で対象 Temurin の URL・SHA-256 を抽出し先頭を除く。JAVA_HOME は I。Windows の JDK 19 以降に限り全コマンドを console_utf8 の対象にする。同じ条件で shim の `launch` により java に `-Dstdout.encoding=UTF-8` と `-Dstderr.encoding=UTF-8`、javac・jar には各々 `-J` を前置した固定引数を渡す。 |
| dotnet | dotnet の内蔵処理で SDK の URL と SHA-512 を取得。DOTNET_ROOT は I、CLI ホームは D/home、NuGet は D/nuget-packages と C/nuget-http。多段探索と PATH 自動追加を無効にし D/home/.dotnet/tools を共有。 |
| rust | manifests.txt の版を抽出し下記 rustup を呼ぶ。D/cargo/bin を共有し RUSTUP_TOOLCHAIN を `V-host` に固定する。 |
| cmake・ninja | タグから対象を選ぶ。CMake はリリースの SHA-256 一覧、Ninja は GitHub の digest。Windows の Ninja 1.11 以降は ninja に console_utf8。 |
| winlibs・winlibs-llvm | 両者ともスレッド方式が `win32` の配布物は除く（DEC-62）。`winlibs` は LLVM の版を含まないタグから LLVM なしの配布物を選ぶ。LLVM の版を含むタグにしかない LLVM なしの配布物は現行では除く（V-16）。`winlibs-llvm` は LLVM を含む配布物に限る。両者とも .sha256 の先頭語で照合。両者とも GCC 13 以降の gcc・g++・c++・cpp・gfortran と対応するターゲット接頭辞付きだけを console_utf8 に含める。LLVM 付きは LIBCLANG_PATH を I/bin にする。 |
| pnpm | 12.0.0 以降のタグと GitHub の digest。直下のネイティブ実体と dist を保持。pn は pnpm、pnpx・pnx は pnpm に dlx を付ける。保存先は DS-36。 |
| dart・flutter | 各 JSON 一覧から取得。Dart は .sha256sum、Flutter は一覧の sha256。各々の PUB_CACHE を D/pub-cache にし、同 bin を共有。両者が有効な `exec` と `env` は dart 側の値を採る。 |
| android-sdk | android-sdk 内蔵処理が配布 XML から URL と SHA-1 を返す。cmdline-tools/latest 配下へ移し bin、platform-tools、emulator を走査。ANDROID_HOME は I、ANDROID_USER_HOME は D/user。JAVA_HOME・ANDROID_SDK_ROOT を除く。requires に java を指定。 |

`auto_reshim` は既定 false。go・node・python・dotnet・rust・pnpm・dart・flutter・android-sdk で有効にする。`default_version` は公開ごとに見直し、node・java・dotnet は最新 LTS 系列、python は新系列公開後およそ半年を前系列とする暫定方針（V-42）、他は未指定とする。`plain_path` は両 WinLibs・flutter・android-sdk に指定する。

rustup は Windows の x86_64-pc-windows-gnu（既定）と msvc 版、Linux の x86_64-unknown-linux-gnu だけを受け付ける。RUSTUP_HOME と CARGO_HOME を D/rustup、D/cargo に設定。未配置なら host 対応の rustup-init を SHA-256 検証後、`-y --no-modify-path --default-toolchain none --profile minimal --default-host <host>` で初期化する。自己更新を止め、同梱定義は `rustup toolchain install V-host --profile default` で指定版を導入する。Windows GNU で D/cargo/config.toml がない場合のみ [Rust の設定例](../../idea/08-tools.md)の対象別 rustflags で3つのリンカー引数を設定し、場所と内容を知らせる。既存ファイルを上書きしない。I/anyver-rustup.txt には目印として `V-host` の1行だけを書き、中継コマンド名を base に返す。単版削除は導入記録の options に保存した host で `rustup toolchain uninstall` を呼ぶ。

新規導入時のみ [準備資料第7.1節](../../idea/13-tool-setup.md)の対象に notes を表示する。Rust は Windows の C/C++ 連携または Linux の C コンパイラー、両 WinLibs はグローバル設定と競合、Linux の .NET は必要なパッケージ、Flutter は Git と Windows のプラグイン要件、Android はライセンス同意と連携手順を案内する。他には付けない。日本語がなければ英語、`-q` では抑止。OS 側の準備と任意設定は変更せず DS-38 で案内する。

## DS-36 追加コマンドと自己更新

- Node.js は両 OS で [Node.js の同梱定義](../../idea/08-tools.md)の guard 本文を post.write で I/anyver-npm-guard.cjs に配置する。Windows に限り I 直下の npm・npx の拡張子なし、.cmd、.ps1 の計6ファイルを post.delete で除く。Linux の bin 内のリンクは残す。shim の launch は選択版の node に npm-cli.js または npx-cli.js を渡す。npm_config_prefix は D/npm、npm_config_cache は C、COREPACK_HOME は C/corepack。Windows は D/npm、Linux は D/npm/bin を共有する。
- npm に限り `--require` で I/anyver-npm-guard.cjs を読み込む。[Node.js の判定表](../../idea/08-tools.md)に従い最初の非オプションが install または別名、グローバル指定あり、後続に npm または npm@ で始まる対象あり、明示の `--prefix` なしの場合だけ、その1回の prefix を I に変更し stderr で対象を1行通知する。update、類似名、対象外形式は素通し。引数・終了コードを保ち、判定処理でファイルを書かない。実体を直接起動した場合や `exec` が先に起動用ファイルを見つけた場合はこの振り分けが働かない。
- Windows の pip・pip3 は選択版の `python.exe -m pip`、python3 は同 exe を使う。`pip install --upgrade pip` はその版だけを更新。pip 追加コマンドは版固有であり、別版にない場合の探索は DS-21。直接起動で追加した分は次の shim 終了時または手動走査で反映する。
- Node.js の定義で `YARN_GLOBAL_FOLDER` を `data/node/yarn` に設定する。npm から追加した yarn 1 のグローバルパッケージと 2 以降の共有キャッシュをここに置き、`clean --tool-caches` でも残す。`YARN_CACHE_FOLDER` は設定せず、1 のキャッシュは移さない（DEC-72）。
- 管理版 pnpm の定義だけで `PNPM_HOME` を D、`PNPM_CONFIG_STATE_DIR` を D/state、`PNPM_CONFIG_CACHE_DIR` を C、`PNPM_CONFIG_UPDATE_NOTIFIER` を `false` にする。ストアの場所は固定せず、別ドライブのストアと npm・corepack 経由の保存先は移さない。プロジェクト指定版の取得と切り替えは妨げない。10 以前に切り替わるとキャッシュ・状態の指定と通知抑制が効かない点を V-58 で確認する（DEC-72・73）。
- shim は pnpm の共有先 D/bin を PATH に加えない。グローバル先が PATH に必要な場合は `anyver exec -- pnpm add -g <名前>` と同様に削除も `exec` を通す。`pnpm setup` や `pnpm self-update` を勧めず、実行後の戻し方を DS-38 に示す。
- 外部が PATH の先頭なら外部、shim 優先で未指定なら素通し。既存の設定・データを消さず D-18・19・24 で実際の選択先を示す。誤って共有先に入れた npm は `npm uninstall -g npm` で除去し、選択版で更新を再試行する。管理対象自体の版変更は use、削除・再導入は DS-19。rustup 自体を削除済みなら `uninstall rust --all` で残る記録を片付けて入れ直す。

## DS-37 VS Code と子プロセス

実行ホストの PATH、作業フォルダー、ワークスペースの版指定を入力にする。Windows 4 シェル・Ubuntu bash の統合端末、タスク、デバッガー、言語拡張、pwsh からの Claude Code・Codex で `current`、`which`、実際の版を照合する。非ログイン子でも DS-22 で継承する。拡張機能の設定は自動編集しない。

CLI と違えば D-04・18、拡張のログと実体指定を確認する。VS Code の全ウィンドウを閉じて `anyver exec -- code .` で起動し直す方法、`where` の導入先を使った個別指定、直接起動で版が固定される条件を説明する。WSL・SSH・Dev Containers は各接続先 Linux のルート、PATH、拡張を使う。[VC-01〜15](../../idea/12-ecosystem.md)でデバッグの停止、Remote の Go または Python を含めて手順と結果を残し、観察のみの項目と合否を分ける。

## DS-38 説明書と復旧案内

`docs/guide/ja/README.md` と `docs/guide/en/README.md` を入口に、導入、全対象の必須設定・任意例・反映時期、[自己更新可否と共存第3.7・3.8節](../../idea/12-ecosystem.md)、VS Code、[既知の残留第7節](../../idea/08-tools.md)、取り除き方を同じ範囲で掲載する。配布用 README.txt と説明書を参照するエラーは `https://github.com/kznagamori/anyver/tree/main/docs/guide` を示す。説明書自体は配布物に含めない。

[準備資料第9節](../../idea/13-tool-setup.md)の全症状から原因候補・確認方法・対処・再確認に引ける表を置く。見つからない場合は登録と再走査、別版なら設定元と PATH、GNU Rust のリンク失敗なら D-22 と導入済み WinLibs のグローバル指定、文字化けなら端末とパイプ、直接起動と DS-25 を分けて案内する。既知の制約、利用者側の作業、代替操作、実行済みの場合の復旧方法を明記する。実測待ちの結果を成功例として掲載しない。
