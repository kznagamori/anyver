# AnyVer 仕様書索引

[質問と決定事項](decisions.md) ／ [ID 対応表](traceability.md) ／ [複数の仕様にまたがる判定条件](#複数の仕様にまたがる判定条件) ／ [保留事項](#保留事項) ／ [ID の付け方](#id-の付け方)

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

### 単体テスト仕様書

[実行環境・再現方法と判定方針](testing/README.md) ／ [単体対象外と代替確認](testing/README.md#単体対象外と代替確認) ／ [ID 対応表](traceability.md)

| ID | 対象 |
| --- | --- |
| UT-01〜UT-23、UT-105〜UT-106 | [設定・版選択・CLI](testing/selection.md) |
| UT-24〜UT-46、UT-107〜UT-108 | [定義・取得・導入・削除](testing/install.md) |
| UT-47〜UT-68、UT-109〜UT-115 | [shim・子環境・再走査](testing/runtime.md) |
| UT-69〜UT-87、UT-116〜UT-120、UT-127 | [登録・診断・更新・配布](testing/integration.md) |
| UT-88〜UT-104、UT-121〜UT-126 | [GUI サービス](testing/gui.md) |

自動化は [DS-04](design/foundation.md#ds-04-自動検証) に従う。テスト ID は仕様を示し、既存資料の試験番号や実施結果とは区別する。

### システムテスト仕様書

機能・性能を要求ごとに判定する。利用者の操作の流れを通して確認する試験は E2E テスト仕様書で扱う。

| ID | 対象 |
| --- | --- |
| 共通 | [実行環境・模擬データ・実行方法・対象外と代替確認](testing/system.md) |
| ST-01〜ST-44 | [自動テスト](testing/system-auto.md)（導入、設定、起動、登録、配布、通信、排他、復旧、隔離） |
| ST-45〜ST-66 | [手動テスト](testing/system-manual.md)（起動性能、端末、開発環境、実ツール、説明書、GUI、[設定元](testing/system-manual.md#st-64)と[診断・案内の照合](testing/system-manual.md#st-65)、[正式版の全対象](testing/system-manual.md#st-66)） |
| 要求別 | [要求・実装・表示と各テストの対応](traceability.md) |

### E2E テスト仕様書

利用者が前の操作で作った状態を引き継ぎ、目的を達成できるかを通して確認する。

| ID | 対象 |
| --- | --- |
| 共通 | [実行環境・模擬データ・実行方法・対象外と代替確認](testing/e2e.md) |
| E2E-01〜E2E-08、E2E-13〜E2E-15 | [自動テスト](testing/e2e-auto.md)（導入から撤去、診断と復旧、版の切り替え、ビルド、追加コマンド、初期化、更新、組み込み・設定の復旧、SDK の準備） |
| E2E-09〜E2E-12、E2E-16〜E2E-17 | [手動テスト](testing/e2e-manual.md)（端末の競合解消、補完と VS Code、GUI と CLI の連携・更新、pip の更新、外部 pnpm との共存） |
| テスト別 | [要求・実装・表示との対応](traceability.md#e2e-テストの対応) |

## 複数の仕様にまたがる判定条件

[ID 対応表](traceability.md)に要求 44 件ごとの実装、表示、テスト仕様の有無を示す。実装は [DS-01〜40](design/foundation.md#ds-01-構成と依存)、表示は [UI-01〜07](ui/gui.md#ui-01-共通操作と状態)。GUI と接点がある 33 件は画面で確認する部分を、残る 11 件は対象外とする理由を記載した。[要求本文と既存資料](traceability.md#要求本文と既存資料)から受け入れ条件と検証番号を照合できる。

| 判定すること | 関連要求 | 主な仕様と根拠 |
| --- | --- | --- |
| 配布時の版指定と実表示、配布単位別の依存、検査の開始時期 | FR-14・30〜32・35、NFR-07・09 | [DS-02](design/foundation.md#ds-02-ビルドと配布)、[DS-03](design/foundation.md#ds-03-第三者ライセンス)、[DS-04](design/foundation.md#ds-04-自動検証)、[DS-13](design/cli.md#ds-13-利用状態とアプリ情報)、[UI-07](ui/gui.md#ui-07-about)。DEC-77〜81・83・85〜88 |
| 設定の優先順、版省略、同順位の比較、未導入と素通し、子への継承 | FR-01〜08・16・17・24 | [DS-09](design/cli.md#ds-09-設定と解決元)、[DS-10](design/cli.md#ds-10-コマンド引数の版確定)、[DS-12](design/cli.md#ds-12-一覧と機械出力)、[DS-21](design/runtime.md#ds-21-コマンドの解決と失敗)、[DS-22](design/runtime.md#ds-22-子環境と継承)、[DS-23](design/runtime.md#ds-23-一回限りの実行)、[DS-24](design/runtime.md#ds-24-シェル用の環境出力)、[UI-02〜04](ui/gui.md#ui-02-ホーム)。DEC-30・31・51・52・63・68・74・84・[92](decisions.md#dec-92-exec-の同一ツールの重複指定)・[93](decisions.md#dec-93-同順位の版の並びと選択)。UT-08・11・55、ST-04・06・60 |
| 定義検証、一覧の期限、照合と展開の失敗、導入後の案内 | FR-01・02・12・13・20・23・24、NFR-05〜08 | [DS-08](design/cli.md#ds-08-引数と応答)、[DS-13](design/cli.md#ds-13-利用状態とアプリ情報)、[DS-15〜18](design/install.md#ds-15-マニフェストの読み込み)、[UI-03](ui/gui.md#ui-03-ツール)。DEC-54・65・70・82 |
| 再走査の待機、衝突、ツール削除と清掃の範囲 | FR-01・09・15・18・25・33、NFR-08 | [DS-07](design/foundation.md#ds-07-排他と公開順)、[DS-19](design/install.md#ds-19-ツール削除)、[DS-20](design/install.md#ds-20-キャッシュ清掃)、[DS-26](design/runtime.md#ds-26-再走査)、[DS-27](design/runtime.md#ds-27-衝突判定と公開)、[UI-03](ui/gui.md#ui-03-ツール)、[UI-05](ui/gui.md#ui-05-診断)、[UI-06](ui/gui.md#ui-06-設定)。DEC-33・39・55・70・72・[97](decisions.md#dec-97-自動清掃では使用中や判定不能の一時物を残す)。UT-108、ST-29・42 |
| 配置先の拒否、権限の例外、登録・取消の確認、台帳と実態、撤去完了 | FR-10・11・16・21〜23、NFR-01・02・05 | [DS-29〜33](design/integration.md#ds-29-ルート選択と導入)、[UI-05](ui/gui.md#ui-05-診断)。DEC-48〜50・53・70・84・89・[91](decisions.md#dec-91-path-区切り文字を含むルート)。DS-40、UT-117、ST-23・61 |
| ツール固有の起動、保存先、自己更新と復旧方法 | FR-08・15・19・20・26〜29・33、NFR-04 | [DS-25](design/runtime.md#ds-25-プロセスと文字コード)、[DS-35〜38](design/ecosystem.md#ds-35-ツール固有の準備)、[UI-05](ui/gui.md#ui-05-診断)。DEC-45・57・60〜62・70〜74 |
| 本体だけを更新した場合の版表示、変更拒否と再操作 | FR-14・31・35、NFR-06・08 | [DS-04](design/foundation.md#ds-04-自動検証)、[DS-07](design/foundation.md#ds-07-排他と公開順)、[DS-16](design/install.md#ds-16-配布一覧とキャッシュ)、[DS-27](design/runtime.md#ds-27-衝突判定と公開)、[DS-34](design/integration.md#ds-34-本体更新)、[DS-39](design/gui.md#ds-39-起動と呼出境界)、[DS-40](design/gui.md#ds-40-画面別の要求と応答)、[UI-01](ui/gui.md#ui-01-共通操作と状態)、[UI-06](ui/gui.md#ui-06-設定)、[UI-07](ui/gui.md#ui-07-about)。DEC-87・90 |
| GUI の直接起動、別配布の展開・撤去、共通メッセージと画面固有の文言 | FR-13・14・31・32・35、NFR-01・02 | [DEC-94](decisions.md#dec-94-gui-実行ファイルを直接起動する)・[95](decisions.md#dec-95-gui-の圧縮配布と登録範囲)・[96](decisions.md#dec-96-共通メッセージと画面固有の文言)。DS-02・03・05・32・34・39・40、UI-01〜07、ST-17・28・58・62、E2E-11・12 |

### 受け入れ条件とテストの照合

[要求ごとの対応](traceability.md#要求実装表示テスト)は各試験の「対象」と双方向に照合する。全 44 件にシステムテストがあり、単体は 42 件、E2E は 40 件を直接判定する。単体 127 件、システム 66 件、E2E 17 件の計 210 件は試験仕様の数で、実施結果は含まない。単体・E2E で扱わない部分は[単体の代替確認](testing/README.md#単体対象外と代替確認)と[E2E の代替確認](testing/e2e.md#対象外と代替確認)に示す。

| 関連要求 | 判定を分ける理由と参照先 | 主な試験 |
| --- | --- | --- |
| FR-01・07・25、NFR-08 | 記録の破損は未導入と起動時の扱いが異なる。展開・退避・記録更新のどこで失敗したかに応じ、残る実体と再試行を照合する（DS-10・18・19・21）。 | UT-33・38・46、ST-03・09・26、E2E-02 |
| FR-05〜07・09・11・20・29 | 別版だけにあるコマンドと未導入指定を分ける。再走査の待機は shim と exec で異なる。通信しない診断では版の桁数から省略形を断定しない（DS-21・23・26・33・35・36）。 | UT-78・107・109・[127](testing/integration.md#ut-127)、ST-07〜09・11・12・14・65、E2E-17 |
| FR-10・21〜23、NFR-01・02 | 台帳が空のときと台帳欠損時で取消対象の探し方が異なる。登録値と現在の PATH、後続処理を含めた撤去結果を個別に確認する（DS-29〜32）。 | UT-116・117、ST-13・23・24・47・48・61 |
| FR-08・15・16・19・25・27〜29・34 | 版の切り替え後にも残る共有データと外部データを区別する。実体・子環境・復旧手順と日英の説明書を照合し、補完には同梱・追加の定義を使う（DS-14・15・19・22・23・26・35〜38）。 | UT-37・114・115、ST-50〜52・54〜57 |
| FR-13・14・20・28・31・32、NFR-04・07〜09 | OS に渡せない NUL は変換処理に直接入力する。パイプは再符号化を避け、配布版の前提と試験を制御する側の依存、通信の期限と試験全体の制限時間を分ける（DS-04・05・17・25）。 | UT-111、ST-17・21・28・34・40・41・44・55、E2E-14・16 |
| FR-03〜07・17・31・35、NFR-06・08 | Windows の同版更新でもリンク・コピーを実体と照合する。GUI は変更直前の版の再照合、失効した計画の拒否、再読後の設定元と診断を確認する（DEC-90、DS-27・34・39・40、UI-01〜07）。 | UT-123、ST-30・43・58〜65、E2E-08・12 |
| FR-01〜03・05・10・20・24、NFR-02 | [正式版の判定](requirements/README.md#公開範囲と完成の判断)には、実配布の同梱対象すべてでシェル別の一覧・おすすめ・導入・切り替えと撤去後の残留の確認が必要（V-18）。 | [ST-66](testing/system-manual.md#st-66) |

## 保留事項

[要求側の未確定事項](requirements/README.md#未確定事項)と[検証計画](../idea/11-decisions.md)に従い、次の判断を保留する。記載した現行条件は変更決定まで維持する。時期はフェーズ番号で示す。実装や合否に影響する次の 8 項目が残るため、仕様レビューは未完了。

| 時期・検証 | 確認まで保留する部分と現行条件 | 影響する ID |
| --- | --- | --- |
| 2a・V-35 | 明示的な .cmd 呼出への追加対応。現在は .exe の shim | FR-05・19、DS-21・27・37 |
| 2a・V-42 | Python の推奨系列を変える時期。暫定は新系列公開後約半年は前系列 | FR-24、DS-10・35、UI-03 |
| 2b・V-06 | Smart App Control の判定方法。未決の間は導入時の検出と D-16 を実装しない。未決のままなら見送りを記録 | FR-11・22、DS-29・33、UI-05 |
| 3・V-16 | LLVM 付きリリースだけにある LLVM なしの配布物の採否。既定は除外 | FR-01・02、DS-16・35、UI-03 |
| 3・4・V-56〜59 | pnpm の版別保存先、外部版との共存とグローバル操作の実測に基づく変更。現在は exec を案内 | FR-15・29、DS-36・38 |
| 5・V-45 | Flutter の通知抑制と dart install の探索範囲。現在は通知を止めず dart pub global activate を案内 | FR-15・27、DS-26・35・38 |
| 5・V-17 | sdkmanager 自身の更新可否。現在は対象パッケージを指定 | FR-27、DS-35・38 |
| 6・V-19、[GUI 第7節](../idea/09-gui.md) | 依存の固定版・前提とひな形（第 7 節の 1〜3）。起動・配布・文言は DEC-94〜96 で確定 | FR-14・31・32・35、DS-01〜05・39・40、UI-01〜07 |

CLI と GUI の版が異なる場合は [DEC-90](decisions.md#dec-90-cli-と-gui-の版が異なるときは-gui-を参照専用にする) により GUI を参照専用とする（FR-31・35、NFR-08、DS-02・04・07・16・27・34・39・40、UI-01・06・07）。

V-60 の yarn 保存先、V-38 の権限、NFR-03 の測定は実測待ち。方針は DEC-72・75・76・89 で決定済み。特に FR-21・22 の権限制限に失敗した場合は [DEC-89](decisions.md#dec-89-ルートの権限制限に失敗したら注意して続行する) の例外を適用する。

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
- 単体テストは `UT-` に 01 からの通し番号を付ける。文書をまたいで一意とし、ID 付き見出しごとに1件とする。
- システムテストは `ST-` に 01 からの通し番号を付ける。自動・手動を通して一意とし、ID 付き見出しごとに1件とする。
- E2E テストは `E2E-` に 01 からの通し番号を付ける。自動・手動を通して一意とし、ID 付き見出しごとに1件とする。
- 新規項目は廃止分を含む同じ種別の最大番号の次を使う。見出し、掲載順や内容の修正で既存の ID を変えない。要求を修正するときは同じ ID の差分と対応表を更新する。
- **一度使用した ID は、項目を削除・廃止した後も再利用しない。** テスト仕様を含む全種別に適用する。廃止時は下表に ID、理由と後継 ID の有無を残す。決定の置き換えは[決定記録](decisions.md)で旧 ID とともに追跡する。

## 廃止した仕様 ID

| 種別 | 廃止 ID | 理由・後継 ID |
| --- | --- | --- |
| FR | なし | — |
| NFR | なし | — |
| DS | なし | — |
| UI | なし | — |
| UT | なし | — |
| ST | なし | — |
| E2E | なし | — |

[既存の要求定義](../idea/01-requirements.md)の 38 件と追加要求 FR-30〜FR-32 を維持した。設計資料の `clean`、`completion`、GUI の 5 画面に FR-33〜FR-35 を付け、現行の要求は計 44 件（機能 35 件、非機能 9 件）。
