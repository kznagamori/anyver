# 09. GUI の方針

GUI は、コマンドラインの機能が完成した後に作ります（[10-roadmap.md](10-roadmap.md) のフェーズ 6）。この資料の目的は 2 つです。

1. GUI の姿と使う技術を決めておきます。
2. **コマンドライン版を作る段階で守るべき、本体側の境界を決めておきます。** GUI を載せる段階で、本体を作り直すことを避けるためです。

フェーズ 1〜5 の実装者が読む必要があるのは、3 節だけです。3 節は、フェーズ 1 に着手する前に読んでください。規則 G-1〜G-9 を守ることは、フェーズ 1 の受け入れ基準に入っています（[10-roadmap.md](10-roadmap.md) の 5 節）。

## 1. GUI の姿

| 項目 | 内容 |
|---|---|
| 種類 | 使うときだけ起動するウィンドウアプリ。常駐せず、タスクトレイにも入りません。 |
| 役割 | コマンドラインと同じ操作を、画面で行えるようにします。コマンドラインでできないことは、GUI でもできません。 |
| 実行ファイル | コマンドライン版とは別の実行ファイル（`anyver-gui`）。同じルートの `bin` に置きます。 |
| 配布 | コマンドライン版とは別の配布物。GUI を使わない利用者は入れる必要がありません。 |
| 処理の共有 | コマンドライン版と同じ Go のパッケージ（`internal/core`）を直接呼びます。コマンドライン版の実行ファイルを起動して出力を読み取る方式は取りません。 |

## 2. 使う技術

| 層 | 技術 | 備考 |
|---|---|---|
| アプリの枠組み | Wails v3 | 安定版（v3.0.0）の公開は 2026-10-26 です（[02-research.md](02-research.md) の 6.4 節）。更新が速いので、バージョンを固定して使います。 |
| 画面 | Svelte と TypeScript | ビルドには Vite を使います。 |
| Windows の描画 | WebView2 | Windows 11 に標準で入っています。 |
| Linux の描画 | GTK4 と WebKitGTK 6.0 | Ubuntu 24.04 以降が対象です。利用者の PC に、これらのライブラリが必要です。 |

Wails v3 は Go 1.26 以上を必要とします。そのため、リポジトリ全体の `go.mod` を 1.26 以上にしておきます。

```text
画面（Svelte + TypeScript）
   │  Wails が生成する呼び出し用のコード
   ▼
GUI 用のサービス（Go、gui パッケージ）  … 画面向けの形に整える薄い層
   │
   ▼
internal/core                           … コマンドライン版と共通の処理
```

## 3. 本体側の境界（フェーズ 1 から守ること）

`internal/core` は、コマンドラインと GUI の両方から呼ばれます。次の規則を、最初の実装から守ってください。

### 規則

| 番号 | 規則 | 理由 |
|---|---|---|
| G-1 | `core` は、標準出力・標準エラー出力に何も書かない。 | GUI には端末がないため。 |
| G-2 | `core` は、標準入力を読まない。確認が必要な操作は、呼び出し側が確認を済ませてから呼ぶ。 | 同上。 |
| G-3 | `core` は、プロセスを終了させない（`os.Exit` を呼ばない）。 | GUI が終了してしまうため。 |
| G-4 | `core` は、カレントフォルダーを自分で調べない。対象のフォルダーは引数で受け取る。 | GUI では、利用者が選んだフォルダーが対象になるため。 |
| G-5 | 時間のかかる処理は `context.Context` を受け取り、取り消しに応じる。 | GUI の「キャンセル」ボタンのため。 |
| G-6 | 結果は構造体で返す。文字列に整形しない。 | 表示の形はコマンドラインと GUI で異なるため。 |
| G-7 | 進捗は、通知用のインターフェースを通じて伝える。 | コマンドラインは進捗バーを、GUI は画面の部品を更新するため。 |
| G-8 | エラーは、種類と引数を持つ型で返す。利用者向けの文章は、呼び出し側がメッセージの一覧から作る。 | 言語の切り替えと、GUI での表示のため。 |
| G-9 | 環境変数や言語の設定を、`core` の中で直接読まない。必要な値は、作成時の設定として受け取る。 | テストと GUI で差し替えられるようにするため。 |

### 形の例

実装の出発点として、形の例を示します。名前や細部は、実装時に変えてかまいません。変えてはいけないのは上の規則です。

```go
package core

// Service は、1 つのルートに対する操作の入口。
type Service struct { /* ... */ }

type Options struct {
    Env      func(string) string // 環境変数の参照（テストで差し替える）
    Platform string              // "windows-x64" など
}

func New(root string, opts Options) (*Service, error)

// 参照系
func (s *Service) Tools(ctx context.Context) ([]ToolInfo, error)
func (s *Service) Installed(ctx context.Context, tool string) ([]InstalledVersion, error)
func (s *Service) Remote(ctx context.Context, tool string, q RemoteQuery) ([]RemoteVersion, error)
func (s *Service) Current(ctx context.Context, dir string) ([]CurrentEntry, error)
func (s *Service) Doctor(ctx context.Context, dir string) ([]Finding, error)

// 更新系。dir は作業フォルダー（コマンドラインではカレントフォルダー。G-4）
// Install の tool が空の場合は、dir で有効な全ツールが対象
func (s *Service) Install(ctx context.Context, dir, tool, versionSpec string, obs Observer) (InstallResult, error)
func (s *Service) Uninstall(ctx context.Context, dir, tool, version string) (UninstallResult, error)
func (s *Service) Use(ctx context.Context, dir string, target Target, tool, versionSpec string, obs Observer) (UseResult, error)
func (s *Service) Unuse(ctx context.Context, target Target, tool string) error
func (s *Service) Reshim(ctx context.Context, tool, version string) error

// PC への組み込みと取り消し。「変更の一覧を作る」と「実行する」に分ける（G-2）
func (s *Service) SetupPlan(ctx context.Context, o SetupOptions) (SetupPlan, error) // 行う変更の一覧
func (s *Service) SetupApply(ctx context.Context, plan SetupPlan) (SetupResult, error)
func (s *Service) SetupUndoPlan(ctx context.Context) (SetupPlan, error) // 取り消す変更の一覧
func (s *Service) SetupUndo(ctx context.Context) (SetupResult, error)

// 確認が必要な削除。「削除するものの一覧を作る」と「実行する」に分ける（G-2）
func (s *Service) UninstallAllPlan(ctx context.Context, tool string) (RemovalPlan, error)
func (s *Service) UninstallAll(ctx context.Context, tool string) error
func (s *Service) SelfUninstallPlan(ctx context.Context, purge bool) (RemovalPlan, error)
func (s *Service) SelfUninstall(ctx context.Context, purge bool) error

// Target は、設定を書き込む先。
type Target struct {
    Global bool
    Dir    string // Global が false のとき、.anyver を置くフォルダー
}

// Observer は、進捗の通知先。
type Observer interface {
    OnEvent(Event)
}

type Event struct {
    Kind    EventKind // StepStart / Progress / StepDone / Warning
    Step    string    // "download" / "verify" / "extract" / "post" / "reshim"
    Tool    string
    Version string
    Current int64     // 進んだ量（ダウンロードではバイト数）
    Total   int64     // 全体の量（不明なら 0）
    Message Message   // Warning（注意）のときの内容
}

// Message は、利用者向けの文章の元になる値。
type Message struct {
    ID   string            // メッセージの一覧のキー
    Args map[string]string // 埋め込む値
}

// Error は、core が返すエラー。
type Error struct {
    Code    Code    // NotFound / NotInstalled / Download / Verify / Busy / Usage / Other
    Message Message
    Hint    Message // 対処の案内（なければ空）
    Cause   error
}
```

`Code` は、コマンドライン版の終了コード（[03-architecture.md](03-architecture.md) の 11 節）に対応します。`Other` が 1、`Usage` が 2、`NotFound` が 3、`NotInstalled` が 4、`Download` が 5、`Verify` が 6、`Busy` が 7 です。`Event` の `Warning` は、同資料の 10 節の「注意」（処理は続ける）に当たります。

`setup` を「変更の一覧を作る」と「実行する」に分けているのは、コマンドラインでも GUI でも、実行の前に利用者へ内容を見せるためです。確認を求めるほかの操作（`setup --undo`、`uninstall --all`、`self uninstall`）も、同じ形に分けます。一覧を表示して確認を取るのは、呼び出し側です（G-2）。

カレントフォルダーで有効な設定を使う処理（`Install`、`Uninstall`、`Use`、`Current`、`Doctor`）は、作業フォルダーを引数 `dir` で受け取ります（G-4）。コマンドラインはカレントフォルダーを、GUI は利用者が選んだフォルダーを渡します。`Use` の `dir` は、結果の表示（そのフォルダーで有効なバージョン）に使います。書き込む先は `Target` で決まります。

例に挙げていないコマンド（`exec`、`env`、`which`、`where`、`clean`、`self update` など）の処理も、同じ規則に従う形で `core` に置きます。

## 4. 画面

画面は 5 つです。

| 画面 | 表示するもの | できる操作 | 対応するコマンド |
|---|---|---|---|
| ホーム | 選んだフォルダーで有効なツールとバージョン、状態、設定元。グローバル設定。 | フォルダーを選ぶ。不足しているものをまとめてインストールする。 | `current`、`install` |
| ツール | マニフェストのあるツールの一覧（同梱のものと、利用者が追加したもの）。選んだツールの、インストール済みのバージョンとインストールできるバージョン。 | インストール、アンインストール、グローバル設定への指定。 | `tools`、`list`、`install`、`uninstall`、`use` |
| プロジェクト | 選んだフォルダーの `.anyver` の内容。 | ツールとバージョンの追加、変更、削除。 | `use -l`、`unuse -l` |
| 診断 | 検査の結果と対処方法。PC への組み込みの状態。 | 再検査。組み込みと、その取り消し（どちらも、実行前に変更の一覧を表示して確認する）。 | `doctor`、`setup`、`setup --status`、`setup --undo` |
| 設定 | 表示言語、ダウンロードしたファイルを残すかどうか、バージョン情報、ルートの場所。 | 設定の変更。キャッシュの削除。 | `config.toml`、`clean`、`version` |

時間のかかる操作（インストールなど）は、進捗を表示し、取り消せるようにします。

## 5. GUI でやらないこと

- タスクトレイへの常駐、起動時の自動実行
- 新しいバージョンの自動確認と通知
- ターミナルの埋め込み、コマンドの実行（`exec`）
- マニフェストの編集
- 管理者権限を必要とする操作

## 6. コマンドライン版との同時実行

GUI とコマンドラインは、同じルートに対して同時に動くことがあります。

- 書き込みを行う操作は、コマンドライン版と同じ排他ロック（[03-architecture.md](03-architecture.md) の 8 節）を使います。ロックを取れない場合、GUI は「他の操作が実行中です」と表示します。
- GUI は、画面を表示するたび、および操作の完了後に、状態を読み直します。コマンドラインで行った変更を取りこぼさないためです。ファイルの監視は行いません。

## 7. フェーズ 6 の開始時に確認すること

GUI の実装を始める時点で、次のことを確認し、[11-decisions.md](11-decisions.md) に記録します。1 と 2 は、同資料の検証項目 V-19 に当たります。結果は、同資料の 4.1 節の表の「結果」の欄に書きます。3〜6 は、決定として同資料の 3 節に記録します。

1. Wails v3 の最新の安定版と、固定するバージョン。
2. Wails v3 が必要とする Go のバージョン、Windows と Ubuntu 24.04 の前提ソフトウェア。
3. Svelte の現行のバージョンと、Wails が提供するひな形。
4. GUI の起動方法（実行ファイルを直接起動するか、`anyver gui` のようなコマンドを追加するか）。
5. GUI の配布物の作り方（圧縮ファイルのままにするか、インストーラーを用意するか）。インストーラーは、スタートメニューへの登録など PC への変更を伴うので、[01-requirements.md](01-requirements.md) の 7 節「守る原則」に照らして判断します。
6. 画面の文言の持ち方（Go 側のメッセージの一覧を画面でも使うか、画面側に別に持つか）。
