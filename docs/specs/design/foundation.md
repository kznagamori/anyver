# 実装仕様　構成・配布・共通処理

[仕様書索引](../README.md) ／ [要求との対応](../traceability.md) ／ [決定記録](../decisions.md)

現状は設計段階。リポジトリには資料、アイコン、指示ファイル検査用の Python とそのテストがある。以下は製品実装後の構成と手順で、現時点では実行できない。対象時期は[要求概要の公開範囲](../requirements/README.md#公開範囲と完成の判断)に従う。

## DS-01 構成と依存

Windows 11 x64 を先行し、フェーズ 4 から Ubuntu 24.04 LTS x64 に対応する。単一モジュール `github.com/kznagamori/anyver`、`go.mod` は Go 1.26 以上、開発用ツールチェーンは 1.27 系。[構成第9節](../../idea/03-architecture.md)の依存制限、DEC-28・67・88 を適用する。

| リポジトリ内の配置 | 責務と依存方向 |
| --- | --- |
| `cmd/anyver/` | 起動、引数とプロセス環境の取得、終了。`internal/cli`（Cobra）から業務処理は `core` のみを呼ぶ。`ui`、`i18n` が表示と翻訳を担当する。 |
| `cmd/anyver-shim/` | 依存閉包は `internal/{layout,resolve,record,launch,shimmsg}`、標準ライブラリ（`net/http`、`log/slog` を除く）、`golang.org/x/sys` に限る。順に配置・解決・記録・起動・エラーと端末判定を担当する。 |
| `internal/` | `core` が `config`、`manifest`、`source`、`installer`、`shimgen`、`setup`、`doctor` を調整。`source` の一覧を `core` が `installer` に渡す。HTTP と照合は `fetch`、展開は `archive`。OS 差は `layout`、`launch`、`shimmsg`、`setup`、`platform`、`shimgen` で分ける。 |
| `manifests/` | 同梱 TOML をこのパッケージから `go:embed` で本体に取り込む。 |
| `cmd/anyver-gui/`、`internal/gui/` | フェーズ 6。起動部と配下の `frontend/`（Svelte、TypeScript、Vite）、Wails v3 の Go サービスから `core` を直接呼ぶ。[GUI 実装](gui.md)を参照。 |
| `scripts/`、`.github/workflows/` | 既存の指示検査に加え、ビルド、導入用スクリプト、配布用 `uninstall.cmd` と `README.txt` を前者に置く。後者で CI とタグ時の配布処理を実行する。 |
| `tests/e2e/`、`tests/results/` | 実行ファイルの結合試験、Git 管理外の生成結果。各パッケージの単体試験は同じディレクトリの `*_test.go`。 |
| `docs/` | 旧構成例の `docs/req/` は現在の `idea/` と `specs/`、検証記録は `plans/`、利用者向けは `guide/{ja,en}/`。旧 `test/e2e/` は開発ガイドの `tests/` 配下に統一する。 |

本体には `github.com/spf13/cobra`、標準 `log/slog`、`github.com/pelletier/go-toml/v2`、`github.com/tidwall/gjson`、Windows API に `golang.org/x/sys/windows`、フェーズ 5 の xz 展開に `github.com/ulikunitz/xz` を使う。通常の利用に Git、外部展開ソフト、スクリプト実行を要求しない。ツール自身の前提は [DS-35](ecosystem.md) で分ける。

## DS-02 ビルドと配布

DEC-78・83・86。ビルド入力は対象コミット、対象 OS・CPU、配布単位と依存一式。リポジトリルートで Go、Git、モジュールを準備する。`go build ./cmd/anyver ./cmd/anyver-shim` はコンパイル確認用。版とライセンスを含めた開発版の動作確認と配布物の作成には次の共通手順を使う。

1. `go run ./scripts/build` を対象 OS の x64 で実行する。通常は CLI と shim の組。GUI はフェーズ 6 に別の配布単位で同じ生成処理を通す。タグ起動の CI は対象のタグを取得し、その参照が HEAD と一致することを確認する。
2. `git tag --points-at HEAD` から [開発ガイド](../../../AGENTS.md#ブランチ運用)のリリースタグ `v<バージョン>` を選ぶ。先頭の `v` だけを除いた文字列を使う。`v0.1.0` は `0.1.0`。数値変換や直近の祖先タグへの遡及はしない。該当なしは `dev`（開発用）。複数ならビルド対象として明示したタグと照合し、一意に決まらない場合や Git の照会失敗時は原因を示して中止する。配布時は対象タグ必須。
3. DS-03 の成果物を用意し、`GOOS` を `windows` または `linux`、`GOARCH` を `amd64` とする。各 main の版文字列の初期値は `dev`。[Go のビルド情報](https://go.dev/src/cmd/go/internal/load/pkg.go#L2469)に `-ldflags` が残るよう、版の検査対象では `GOFLAGS` 由来を含め `-trimpath` を無効にする。`go build -ldflags "-X main.version=<版>" -o <出力先> ./cmd/<対象>` で同じ版を埋め込む。`version` と `--info` は本体、About は GUI 自身の値を使い、実行時に Git は呼ばない。ビルド用コマンドは Go 標準の `debug/buildinfo.ReadFile` で bin 内の本体と shim のビルド情報を読み、`Settings` の `-ldflags` にある `-X main.version=` の値が各1件で、双方とも対象版に一致することを確認する。読取不能・欠落・不一致は対象ファイルを示し梱包前に止める。GUI も同じ読取処理を用いる。ここで照合できるのはビルド時の指定。CLI は手順4の `version` と `--info`、GUI は About サービスの実際の版も対象版と照合する。
4. 独立した作業先の `bin/` に `anyver` と `anyver-shim`（Windows は `.exe`）を置く。直下に `README.txt`、`LICENSE` を複製した `LICENSE.txt`、Windows のみ `uninstall.cmd` を置く。親フォルダーを挟まず Windows は `anyver-windows-x64.zip`、Linux は実行権限を保ち `anyver-linux-x64.tar.gz` にする。梱包前の動作確認には別の一時ルートに複製した `bin/anyver --help`、`bin/anyver version`、`bin/anyver --info` を使う。列挙した配布ファイルだけを梱包し、検査時のログや設定、GUI、説明書を含めない。
5. 版・ライセンス・内容を照合し、同一タグの対象 OS 全てで検査に成功してから、アーカイブごとの値を単一の `SHA256SUMS` にまとめ、「16進値 空白 ファイル名」を1行ずつ出す。GitHub Actions から同じ手順を呼ぶ。v0.1.0 から Windows 版と一覧と `install.ps1`、v0.3.0 から Linux 版と `install.sh` もリリース対象。失敗した構成や前回の成果物を公開しない。[配布仕様第1節](../../idea/06-shell-integration.md)を参照。

## DS-03 第三者ライセンス

1. 配布単位・対象 OS・ビルド条件を固定する。ビルド用コマンドが `go list -deps -json` で各入口から到達する Go パッケージを列挙する。標準と自プロジェクトを分け、置換先も含め実際に使う第三者のパッケージ、モジュール、版、実体ディレクトリを対応付ける。CLI と shim は和集合。開発・テストにだけ使う依存は除く。
2. GUI ではその Go 依存と、Vite の配布バンドルに取り込む直接・間接パッケージを出力モジュールと依存の固定情報から照合する。ビルド専用依存は除き、CLI 用一覧を流用しない。
3. 各パッケージから適用されるライセンス本文を同梱の原文から収集する。個別のライセンスを見落とさず、同じ本文をまとめる場合も対象名と版を全て列挙する。名前と版で整列し、見出しと本文を分離して原文を省略・翻訳せず連結する。
4. リポジトリルートの `THIRD-PARTY-LICENSES.txt` を構成ごとに新規生成して置換する。生成と取り込みは構成ごとに別作業ツリーまたは直列で行う。生成物を対象の Go パッケージ内へ複製して `go:embed` で取り込む。生成前でもコンパイル・単体検査ができるよう本文の受け渡し口は常設し、走査前に前回の生成コードと本文の写しを対象から外す。取り込み用の Go ファイルを複製後に生成する。走査と最終ビルドの依存集合が変わらないよう、埋め込みに使う標準パッケージ以外の import を増やさない。最終ビルド前に生成物との一致を必ず検査する。
5. CLI は DS-13 の見出しに続く全バイト、GUI は DS-40 の About サービスが返す本文を今回の生成物と自動照合する。GUI の画面自体は DEC-87 の手動検査で確認する。走査不能、本文欠落、生成・複製・取り込み失敗、不一致はパッケージまたはファイル、原因を示して配布用ビルドを失敗させる。対象を直して走査から再実行する（DEC-79・80）。

## DS-04 自動検証

[ロードマップ第9節](../../idea/10-roadmap.md)、DEC-85・87。GitHub Actions の Windows 最新環境と Ubuntu 24.04 で `go vet ./...`、`go test ./...`、本体と shim のコンパイル、定義と依存の検査を行う。結合試験は Windows から始め、Ubuntu はフェーズ 4 から加える。DS-02 の梱包と `--info`・第三者ライセンスの検査は各 OS の初回公開から必須とする（Windows は 2b、Ubuntu は 4、DEC-83）。GUI の配布検査はフェーズ 6 から行う。

- Go 標準 `testing` で単体と結合を分け、結合用はテスト側のビルド制約 `integration` を付けて `go test -tags integration -count=1 ./tests/e2e/...` で実行する。`go list -deps ./cmd/anyver-shim` を DS-01 と突き合わせ、同梱定義を全対象で読み込む。
- `t.TempDir` に独立ルート、複数版の確認用実行ファイル、テスト版の本体・shim を用意。`net/http/httptest` で一覧、配布物、照合値と失敗応答を返す。ローカル TOML から接続し、外部通信を遮断して取得・照合・導入・切替・実行・撤去を通す。失敗時の 5・6・126、接続回数と前後のファイル差分も採取する。
- レジストリの読書き（システム・ユーザー PATH の探索を含む）、プロファイル先、ポリシー照会結果、内蔵の一覧・GitHub API・本体更新の基点は単体では注入する。結合用の本体を別途ビルドするときも `go build -tags integration` を明示し、この本体だけが試験先への差し替えを受け付ける。導入・更新試験にはこの本体を含む模擬配布物と対応する照合値を使い、導入スクリプトは先頭の配布元・既定の場所・レジストリキーを変更した写しを使う。配布版では同じ試験用指定を与えても差し替えできないことを、実設定への書き込みや外部通信を伴わない検査で確認する。
- `os/exec` で PowerShell 5.1・7、cmd、Git Bash、Ubuntu の bash を個別起動し、作業場所、環境、入出力を制御し stdout・stderr・終了状態を別々に収集する。利用者の実設定を操作しない。GUI サービスには Go のテストから直接、選択先・context・通知先を渡す。端末なしでの結果と CLI の照合、進捗後の取消、再操作、競合時の無変更を確認する。DEC-90 は同版・異版・本体欠損・計画提示後の本体更新を再現し、設定と About の版、参照専用時の全変更操作の拒否、配布一覧取得前後のキャッシュと管理状態の無変更、同版への復帰後の再操作を検査する。
- 実配布元（rustup を含む）、基準機、端末操作、AI、VS Code、GUI の5画面と About は実機確認を分ける。手順・条件・結果・未判定の理由を記録し、CI 成功で代用しない。

## DS-05 共通サービス

[GUI 第3節 G-1〜G-9](../../idea/09-gui.md)をフェーズ 1 から適用する。呼び出し側からルート、OS・CPU、環境参照、設定を渡してサービスを構成し、操作ごとに対象ディレクトリ、入力、取消可能な context を渡す。書込先は `Target{Global,Dir}` で表示対象と分ける。共通処理は現在地、環境、言語を直接取得せず、標準入出力、確認、翻訳、プロセス終了を呼び出し側に委ねる。

| 境界 | 返す値と呼び出し側の処理 |
| --- | --- |
| 参照 | 一覧、状態、起動先、診断項目を型付きで返す。空配列、部分結果とエラー、結果なしを区別する。CLI 側で [CLI 契約](cli.md)に従い整形する。 |
| 変更 | 対象、確定版、変更済み・残留・失敗の一覧。確認を要する処理は計画と適用に分ける。承諾前には変更しない。ロック後に差分が変われば再計画し、未承諾分を適用しない。 |
| 通知 | `Event{Kind,Step,Tool,Version,Current,Total,Message}`。開始・進捗・完了・注意を download、verify、extract、post、reshim 等の段階ごとに送る。取得量はバイト、総量不明は 0。 |
| 失敗・取消 | `Error{Code,Message,Hint,Cause}`。本文と対処はメッセージ ID と引数。取消は待機・通信・展開を止め、確定前の一時物を片付ける。置換中は完了または復元まで整合性を保ち、後続の処理を開始しない。既に完了した項目を結果に残し、ロック解放後に呼出元に制御を返す。 |

## DS-06 ルートと保存形式

`layout` は実行ファイルのあるフォルダーの親をルートとする。Linux では `/proc/self/exe` の指す実体を使う。環境変数で変更しない。以下はルート相対。`bin/` は配布ファイル、`shims/` は PATH 登録先、`installs/T/V/` はツール T の版 V の実体、`data/T/` は永続データ。状態 JSON は UTF-8、BOM なし、`schema` は整数 1、日時は UTC の RFC 3339 秒単位。[構成第7節の記録例](../../idea/03-architecture.md)を適用する。

| パス | 内容と再作成の根拠 |
| --- | --- |
| `state/installs/T/V.json` | `tool, version, platform, installed_at`、`bin_dirs`（ルート相対の `path` と Unix ナノ秒の `mtime`、不存在は 0）、`bins`（名前→相対パス）、`launch`（名前→実体と固定引数の配列）、`base`（導入時の本体名を昇順）、`options, env`（文字列の表）、`auto_reshim`（真偽）、`console_utf8`（展開済み名の配列）。 |
| `state/shared/T.json` | 共有先があるときの `tool, bin_dirs, bins`。最後の版を外したら記録を消し、次回の導入時に再走査。 |
| `state/shims.json` | `shim_build`、`commands`（コマンド→ツール名配列）、`skipped`（除外名→外部パス）。[索引再生成](runtime.md)で復旧する。 |
| `config/`、`state/setup.json`、`state/backup/` | [設定](cli.md)、[登録台帳と手動復旧用控え](integration.md)。 |
| `cache/{downloads,versions,T}/`、`tmp/`、`logs/` | [取得物・一覧・一時物](install.md)、ツールのキャッシュと診断ログ。導入判定に使わない。 |

`bins` と `bin_dirs` は区切りを `/` に統一。`launch` と `env` は OS の形式で保存し、起動時に展開するのは `{root}` だけ。前身からの移行は対象外。更新では現行形式を保持し、未知の schema を現行として解釈しない。異なる書式への自動変換は未定義。非互換を検出した場合は復旧操作前に原本の控えを取り、対応版に戻して確認する。再作成可能な記録は読取不能（開けない・JSON 不正・schema 違い）の場合も破損時と同じ手順を使う。破損の場合は一覧を再取得、共有・索引を再走査、導入記録は `base` と `options` を推定せず該当版を再導入する。設定の誤りは原文を直す。

## DS-07 排他と公開順

- `state/lock` を Windows は `LockFileEx`、Linux は `flock` で取得。導入確定、削除、グローバル変更、GUI 設定保存、再走査、清掃、登録・取消、本体更新・撤去で共有し、30 秒で取れなければ変更せず Busy。`reshim --no-wait` と `exec` 後の自動再走査は待たず、競合時は再走査を見送る。前者は 0、後者は子の終了コードを返す（DS-26）。参照と shim 起動は待たない。
- 確認・通常の取得と展開はロック外。初回は承諾後または確認不要と判定後にロック用の親フォルダーとファイルを用意する。入力エラー、確認拒否・確認不能、自動再走査や `--no-wait` のロック競合では、起動時の清掃や shim の置換も行わない。ロック取得後、GUI は DS-39 の版を再照合する。次に CLI・GUI とも変更対象と承諾済みの計画を再確認し、変更を開始できる段階で DS-27 の版を比較する。内蔵 rustup は共有先を変更するため呼び出しから記録までロック内。`.anyver` の編集だけならロック不要。各ファイルは同じ場所の一時ファイルを書き終えて閉じ、名前変更で切り替える。複数ファイルは各操作の順で公開し、索引を最後に更新する。
- Windows の名前変更・削除・ハードリンク作成のアクセス拒否と共有違反は 100 ms 間隔、合計 2 秒まで再試行。旧実体は `tmp/` に退避し、復元が不要になったら自身の一時物を終了前に削除する。残留は次回の書込ロック取得後に `tmp/` 直下の更新から24時間以上の項目（その操作自身の作業中の一時物を除く）だけ削除を試みる。失敗分は残す。明示的な `clean` は DS-20 に従う。
