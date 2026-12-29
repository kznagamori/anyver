# AnyVer 仕様書索引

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
| [質問と決定事項](decisions.md) | 質問のルール、既存の決定、DEC-75〜DEC-84 |
| [ID 対応表](traceability.md) | 要求ごとの本文へのリンク、定義元、関連する既存の試験・検証項目 |

実装・表示・テストの個別仕様は未整備。詳細の参照先は[設計資料の索引](../idea/README.md)とする。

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

- 機能要求は `FR-`、非機能要求は `NFR-`、決定は `DEC-` に、種別ごとに独立した通し番号を付ける。番号は 01 から始め、10 未満は先頭に 0 を付ける。
- 新規項目は廃止分を含む同じ種別の最大番号の次を使う。見出し、掲載順や内容の修正で既存の ID を変えない。要求を修正するときは同じ ID の差分と対応表を更新する。
- 廃止時は下表に ID、理由と後継 ID の有無を残す。削除済み・廃止済みの ID は再利用しない。決定の置き換えは[決定記録](decisions.md)で追跡する。

## 廃止した要求 ID

| 種別 | 廃止 ID | 理由・後継 ID |
| --- | --- | --- |
| FR | なし | — |
| NFR | なし | — |

[既存の要求定義](../idea/01-requirements.md)の 38 件と追加要求 FR-30〜FR-32 を維持した。設計資料の `clean`、`completion`、GUI の 5 画面に FR-33〜FR-35 を付け、現行の要求は計 44 件（機能 35 件、非機能 9 件）。
