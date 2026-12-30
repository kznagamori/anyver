# AnyVer 仕様書索引

[質問と決定事項](decisions.md) ／ [ID 対応表](traceability.md) ／ [保留事項](#保留事項) ／ [ID の付け方](#id-の付け方)

## 要求仕様書

[要求仕様書の概要](requirements/README.md)から、対象環境、公開範囲、受け入れの前提、未確定事項を確認できる。

| 文書 | 内容 |
| --- | --- |
| [機能要求](requirements/functional.md) | FR-01〜FR-35。導入、切り替え、実行、診断、取り消し、他ツールとの連携、アプリ情報、キャッシュ削除、入力補完、GUI |
| [目的と要求の対応](requirements/README.md#目的と要求の対応) | 設計資料の 6 つの目的と判定する要求 |
| [似た操作の違いと理由](requirements/README.md#似た操作の違いと理由) | 導入、切り替え、実行環境、取り消し、情報表示の使い分け |
| [自動処理向けの出力](requirements/README.md#自動処理向けの出力) | `--json` の対象と確認方法 |
| [未確定事項](requirements/README.md#未確定事項) | 検証時期と次の設計への影響 |
| [FR-30 CLI の info オプション](requirements/functional.md#fr-30-cli-の-info-オプション) | 初回公開から必須の `anyver --info` と設定エラー時の扱い |
| [FR-31 GUI の About ウィンドウ](requirements/functional.md#fr-31-gui-の-about-ウィンドウ) | 右端のアイコン、アプリ情報、ライセンスの TextBox |
| [FR-32 第三者ライセンスの自動生成と取り込み](requirements/functional.md#fr-32-第三者ライセンスの自動生成と取り込み) | 使用パッケージの走査と `THIRD-PARTY-LICENSES.txt` の生成・利用 |
| [非機能要求](requirements/nonfunctional.md) | NFR-01〜NFR-09。環境への影響、性能、透過性、非対話実行、通信、依存、更新、検証 |

## 実装仕様書

要求と[決定記録](decisions.md)を適用し、[既存の設計資料](../idea/README.md)の詳細表・定義例を各仕様から参照する。以下は実装予定の仕様で、実装・検証の完了を示すものではない。

| ID | 仕様書 | 対象 |
| --- | --- | --- |
| DS-01〜07 | [構成・配布・共通処理](design/foundation.md) | 技術、配置、タグとビルド、ライセンス、自動テスト、共通サービス、保存、排他 |
| DS-08〜14 | [CLI と版の選択](design/cli.md) | 出力先、終了コード、言語、設定、選択、JSON、アプリ情報、補完 |
| DS-15〜20 | [定義・取得・導入・削除](design/install.md) | マニフェスト、キャッシュ、通信、検証、展開、削除と復旧 |
| DS-21〜28 | [shim・実行環境・索引](design/runtime.md) | 解決、継承、exec、env、起動、再走査、性能 |
| DS-29〜34 | [導入スクリプト・登録・診断・更新](design/integration.md) | 配布物の取得、シェル連携、取消、doctor、本体の更新 |
| DS-35〜38 | [同梱ツール・開発環境・説明書](design/ecosystem.md) | ツール別の差、自己更新、VS Code、利用者向けの案内 |
| DS-39〜40 | [GUI サービス](design/gui.md) | 起動、共通処理の呼出方法、画面別の入出力 |

## 表示仕様書

[GUI の表示仕様](ui/gui.md)はフェーズ 6 の [共通操作](ui/gui.md#ui-01-共通操作と状態)、[ホーム](ui/gui.md#ui-02-ホーム)、[ツール](ui/gui.md#ui-03-ツール)、[プロジェクト](ui/gui.md#ui-04-プロジェクト)、[診断](ui/gui.md#ui-05-診断)、[設定](ui/gui.md#ui-06-設定)、[About](ui/gui.md#ui-07-about)（UI-01〜07）を扱う。CLI・shim・導入スクリプトの出力と API 応答は表示仕様の対象外で、実装仕様に定める。

## テスト仕様書

未作成。[ID 対応表](traceability.md)に要求・実装・表示・テストの対応と既存資料の試験番号を分けて示す。自動化の方式は [DS-04](design/foundation.md#ds-04-自動検証) に従う。

## 保留事項

[要求側の未確定事項](requirements/README.md#未確定事項)と[検証計画](../idea/11-decisions.md)に従い、次の判断だけを保留する。記載した現行条件は変更決定まで維持する。時期はフェーズ番号で示す。

| 時期・検証 | 確認まで保留する部分と現行条件 | 影響する ID |
| --- | --- | --- |
| 2a・V-35 | 明示的な .cmd 呼出への追加対応。現在は .exe の shim | FR-05・19、DS-21・27・37 |
| 2a・V-42 | Python の推奨系列を変える時期。暫定は新系列公開後約半年は前系列 | FR-24、DS-10・35、UI-03 |
| 2b・V-06 | Smart App Control の判定方法。未決の間は導入時の検出と D-16 を実装しない。未決のままなら見送りを記録 | FR-11・22、DS-29・33、UI-05 |
| 3・V-16 | LLVM 付きリリースだけにある LLVM なしの配布物の採否。既定は除外 | FR-01・02、DS-16・35、UI-03 |
| 3・4・V-56〜59 | pnpm の版別保存先、外部版との共存とグローバル操作の実測に基づく変更。現在は exec を案内 | FR-15・29、DS-36・38 |
| 5・V-45 | Flutter の通知抑制と dart install の探索範囲。現在は通知を止めず dart pub global activate を案内 | FR-15・27、DS-26・35・38 |
| 5・V-17 | sdkmanager 自身の更新可否。現在は対象パッケージを指定 | FR-27、DS-35・38 |
| 6・V-19、[GUI 第7節](../idea/09-gui.md) | 依存の固定版・前提とひな形、直接起動か CLI 経由か、圧縮配布かインストーラーか、文言を Go と共有するか。サービス境界、配置と検証範囲は確定 | FR-14・31・32・35、DS-01〜05・39・40、UI-01〜07 |

CLI と GUI の版が異なる場合は [DEC-90](decisions.md#dec-90-cli-と-gui-の版が異なるときは-gui-を参照専用にする) により GUI を参照専用とする（FR-31・35、NFR-08、DS-39、UI-01）。この条件は GUI 配布形式の決定を待たずに適用する。

V-60 の yarn 保存先、V-38 の権限、NFR-03 の測定は実測待ち。方針は DEC-72・75・76・89 で決定済み。特に FR-21 の権限制限に失敗した場合は [DEC-89](decisions.md#dec-89-ルートの権限制限に失敗したら注意して続行する) の例外を適用する。

## 操作と要求の索引

| 操作・確認事項 | 要求本文 |
| --- | --- |
| `install`、`list`、`tools`、`where` と定義の追加 | [FR-01](requirements/functional.md#fr-01-指定版の導入)、[FR-02](requirements/functional.md#fr-02-導入済みと配布中の版の一覧)、[FR-12](requirements/functional.md#fr-12-ローカルのツール定義)、[FR-24](requirements/functional.md#fr-24-おすすめの版の選択) |
| `use`、`unuse`、`current` と一時上書き | [FR-03](requirements/functional.md#fr-03-ユーザーとプロジェクトの版指定)、[FR-04](requirements/functional.md#fr-04-一時的な版の上書き)、[FR-05](requirements/functional.md#fr-05-実行場所に応じた自動切り替え) |
| `which`、外部への素通し、未導入の扱い | [FR-06](requirements/functional.md#fr-06-外部コマンドへの素通し)、[FR-07](requirements/functional.md#fr-07-未導入版の実行防止) |
| `exec`、`env`、PATH の優先順と子への継承 | [FR-08](requirements/functional.md#fr-08-実行環境とデータの分離)、[FR-16](requirements/functional.md#fr-16-プロジェクトと仮想環境の優先)、[FR-17](requirements/functional.md#fr-17-子プロセスへの設定の引き継ぎ) |
| `reshim`、追加コマンドの共有と衝突 | [FR-09](requirements/functional.md#fr-09-コマンドの増減の自動反映)、[FR-15](requirements/functional.md#fr-15-追加コマンドの即時利用と共有)、[FR-18](requirements/functional.md#fr-18-追加コマンドによる上書きの防止) |
| `setup`、`self uninstall`、一行での導入と配置先 | [FR-10](requirements/functional.md#fr-10-組み込みと取り消し)、[FR-21](requirements/functional.md#fr-21-ルートの選択)、[FR-22](requirements/functional.md#fr-22-一行での導入と失敗時の復元) |
| `doctor`、表示言語、引数なし、`version`、説明書 | [FR-11](requirements/functional.md#fr-11-環境診断)、[FR-13](requirements/functional.md#fr-13-日本語と英語の案内)、[FR-23](requirements/functional.md#fr-23-利用可否と次の操作の案内)、[FR-26](requirements/functional.md#fr-26-症状から引ける説明書) |
| ツールの準備・更新、VS Code、日本語出力と共存 | [FR-19](requirements/functional.md#fr-19-vs-code-での利用)、[FR-20](requirements/functional.md#fr-20-ツール別の前提と準備)、[FR-27](requirements/functional.md#fr-27-パッケージ管理コマンド自身の更新)、[FR-28](requirements/functional.md#fr-28-日本語の出力とコンソールの復元)、[FR-29](requirements/functional.md#fr-29-外部の-nodejs-系ツールとの共存) |
| `uninstall`、`clean`、`completion` | [FR-25](requirements/functional.md#fr-25-ツール単位の初期化)、[FR-33](requirements/functional.md#fr-33-キャッシュと一時ファイルの削除)、[FR-34](requirements/functional.md#fr-34-シェルの入力補完) |
| `--info`、About、第三者ライセンス | [FR-30](requirements/functional.md#fr-30-cli-の-info-オプション)、[FR-31](requirements/functional.md#fr-31-gui-の-about-ウィンドウ)、[FR-32](requirements/functional.md#fr-32-第三者ライセンスの自動生成と取り込み) |
| GUI との処理共有と管理画面 | [FR-14](requirements/functional.md#fr-14-将来の-gui-との処理の共有)、[FR-35](requirements/functional.md#fr-35-gui-での環境管理) |
| 常設変更と取り消し、shim の起動性能と透過性 | [NFR-01](requirements/nonfunctional.md#nfr-01-常設変更の限定)、[NFR-02](requirements/nonfunctional.md#nfr-02-取り消し可能性)、[NFR-03](requirements/nonfunctional.md#nfr-03-shim-の起動性能)、[NFR-04](requirements/nonfunctional.md#nfr-04-shim-の透過性) |
| 非対話実行、通信、前提ソフト、`self update`、外部回線なしの検証 | [NFR-05](requirements/nonfunctional.md#nfr-05-非対話での実行)、[NFR-06](requirements/nonfunctional.md#nfr-06-通信の限定)、[NFR-07](requirements/nonfunctional.md#nfr-07-外部プログラムへの依存の制限)、[NFR-08](requirements/nonfunctional.md#nfr-08-失敗時に再試行できる更新)、[NFR-09](requirements/nonfunctional.md#nfr-09-外部回線なしでの自動検証) |

## ID の付け方

- 機能要求は `FR-`、非機能要求は `NFR-`、決定は `DEC-`、実装仕様は `DS-`、表示仕様は `UI-` に、種別ごとに独立した通し番号を付ける。番号は 01 から始め、10 未満は先頭に 0 を付ける。実装・表示の各 ID 付き見出しを1項目とし、表や手順はその項目の一部とする。
- 新規項目は廃止分を含む同じ種別の最大番号の次を使う。見出し、掲載順や内容の修正で既存の ID を変えない。要求を修正するときは同じ ID の差分と対応表を更新する。
- **一度使用した ID は、項目を削除・廃止した後も再利用しない。** テスト仕様を含む全種別に適用する。廃止時は下表に ID、理由と後継 ID の有無を残す。決定の置き換えは[決定記録](decisions.md)で旧 ID とともに追跡する。

## 廃止した仕様 ID

| 種別 | 廃止 ID | 理由・後継 ID |
| --- | --- | --- |
| FR | なし | — |
| NFR | なし | — |
| DS | なし | — |
| UI | なし | — |

[既存の要求定義](../idea/01-requirements.md)の 38 件と追加要求 FR-30〜FR-32 を維持した。設計資料の `clean`、`completion`、GUI の 5 画面に FR-33〜FR-35 を付け、現行の要求は計 44 件（機能 35 件、非機能 9 件）。
