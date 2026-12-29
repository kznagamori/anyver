# AnyVer 仕様書索引

[要求仕様書の概要](requirements/README.md)から、対象環境、公開範囲、受け入れの前提、未確定事項を確認できる。

| 文書 | 内容 |
| --- | --- |
| [機能要求](requirements/functional.md) | FR-01〜FR-32。導入、切り替え、実行、診断、取り消し、他ツールとの連携、アプリ情報とライセンスの表示 |
| [目的と要求の対応](requirements/README.md#目的と要求の対応) | 設計資料の 6 つの目的と判定する要求 |
| [似た操作の違いと理由](requirements/README.md#似た操作の違いと理由) | 導入、切り替え、実行環境、取り消し、情報表示の使い分け |
| [未確定事項](requirements/README.md#未確定事項) | 検証時期と次の設計への影響 |
| [FR-30 CLI の info オプション](requirements/functional.md#fr-30-cli-の-info-オプション) | 初回公開から必須の `anyver --info` と設定エラー時の扱い |
| [FR-31 GUI の About ウィンドウ](requirements/functional.md#fr-31-gui-の-about-ウィンドウ) | 右端のアイコン、アプリ情報、ライセンスの TextBox |
| [FR-32 第三者ライセンスの自動生成と取り込み](requirements/functional.md#fr-32-第三者ライセンスの自動生成と取り込み) | 使用パッケージの走査と `THIRD-PARTY-LICENSES.txt` の生成・利用 |
| [非機能要求](requirements/nonfunctional.md) | NFR-01〜NFR-09。環境への影響、性能、透過性、非対話実行、通信、依存、更新、検証 |
| [質問と決定事項](decisions.md) | 質問のルール、既存の決定、DEC-75〜DEC-83 |
| [ID 対応表](traceability.md) | 要求ごとの本文へのリンク、定義元、関連する既存の試験・検証項目 |

実装・表示・テストの個別仕様は未整備。詳細の参照先は[設計資料の索引](../idea/README.md)とする。

## ID の付け方

- 機能要求は `FR-`、非機能要求は `NFR-`、決定は `DEC-` に、種別ごとに独立した通し番号を付ける。番号は 01 から始め、10 未満は先頭に 0 を付ける。
- 新規項目は廃止分を含む同じ種別の最大番号の次を使う。見出し、掲載順や内容の修正で既存の ID を変えない。要求を修正するときは同じ ID の差分と対応表を更新する。
- 廃止時は下表に ID、理由と後継 ID の有無を残す。削除済み・廃止済みの ID は再利用しない。決定の置き換えは[決定記録](decisions.md)で追跡する。

## 廃止した要求 ID

| 種別 | 廃止 ID | 理由・後継 ID |
| --- | --- | --- |
| FR | なし | — |
| NFR | なし | — |

[既存の要求定義](../idea/01-requirements.md)の 38 件を維持し、FR-30〜FR-32 を追加した。現行の要求は計 41 件。
