# 要求 ID 対応表

[仕様書索引](README.md)に戻る。実装・表示・テスト仕様の新しい ID は未採番。現段階では既存資料の節と関連項目を示す。各行の要求本文に受け入れ条件があり、右欄は実施結果を表さない。

資料番号は [01 要求](../idea/01-requirements.md)、[03 構成](../idea/03-architecture.md)、[04 CLI](../idea/04-cli.md)、[05 shim](../idea/05-shim.md)、[06 組み込み](../idea/06-shell-integration.md)、[07 マニフェスト](../idea/07-manifest.md)、[08 ツール](../idea/08-tools.md)、[09 GUI](../idea/09-gui.md)、[10 ロードマップ](../idea/10-roadmap.md)、[12 連携](../idea/12-ecosystem.md)、[13 準備](../idea/13-tool-setup.md)を指す。

S は 05、I は 06、G は 09 の境界規則、P0 は 10、PK と VC は 12、V は [11 の検証項目](../idea/11-decisions.md)を参照する。DEC-75 以降は[決定記録](decisions.md)にある。FR-23 の未設定時の表示には DEC-82 を適用する。 FR-16 の PATH 末尾の判定には [DEC-84](decisions.md#dec-84-path-末尾の-shims-の判定) を適用する。

| 要求 | 関連する資料と節 | 主な試験・検証項目または確認箇所 |
| --- | --- | --- |
| [FR-01 指定版の導入](requirements/functional.md#fr-01-指定版の導入) | 03 §5・12、04 §3・4、07 §4.5 | ロードマップ §5〜8、V-16、V-55 |
| [FR-02 導入済みと配布中の版の一覧](requirements/functional.md#fr-02-導入済みと配布中の版の一覧) | 04 §2・3 | ロードマップ §5・6、V-16 |
| [FR-03 ユーザーとプロジェクトの版指定](requirements/functional.md#fr-03-ユーザーとプロジェクトの版指定) | 03 §3、04 §3・6 | ロードマップ §5、S-17 |
| [FR-04 一時的な版の上書き](requirements/functional.md#fr-04-一時的な版の上書き) | 03 §3、04 §4・8 | ロードマップ §5、S-09 |
| [FR-05 実行場所に応じた自動切り替え](requirements/functional.md#fr-05-実行場所に応じた自動切り替え) | 03 §3、04 §3・4、05 §3、06 §9 | S-10、S-12、I-08、VC-02、V-35 |
| [FR-06 外部コマンドへの素通し](requirements/functional.md#fr-06-外部コマンドへの素通し) | 04 §4、05 §3〜5・7・9・12 | S-08、S-09、S-21 |
| [FR-07 未導入版の実行防止](requirements/functional.md#fr-07-未導入版の実行防止) | 04 §3・9、05 §7 | S-09、I-07 |
| [FR-08 実行環境とデータの分離](requirements/functional.md#fr-08-実行環境とデータの分離) | 03 §6、04 §4、05 §4、07 §4.7 | S-18、PK-11、PK-14 |
| [FR-09 コマンドの増減の自動反映](requirements/functional.md#fr-09-コマンドの増減の自動反映) | 03 §8、04 §4、05 §8〜10 | S-11、S-14、S-24、S-25、手動の再走査範囲と破損時の案内 |
| [FR-10 組み込みと取り消し](requirements/functional.md#fr-10-組み込みと取り消し) | 04 §5、06 §2〜6 | I-03、I-04、I-06、I-10、I-17、I-20、I-21 |
| [FR-11 環境診断](requirements/functional.md#fr-11-環境診断) | 06 §2.5・8 | D-04 と D-18 の PATH の違い、I-07、VC-04、V-06 |
| [FR-12 ローカルのツール定義](requirements/functional.md#fr-12-ローカルのツール定義) | 04 §3、07 §2・4・7 | ロードマップ §5、I-07 |
| [FR-13 日本語と英語の案内](requirements/functional.md#fr-13-日本語と英語の案内) | 03 §10・11、05 §7 | S-09、V-51 |
| [FR-14 将来の GUI との処理の共有](requirements/functional.md#fr-14-将来の-gui-との処理の共有) | 09 §3 | G-1〜G-9、ロードマップ §5、V-19 |
| [FR-15 追加コマンドの即時利用と共有](requirements/functional.md#fr-15-追加コマンドの即時利用と共有) | 04 §4、05 §8、12 §5 | PK-01〜PK-02、PK-07〜PK-08、PK-12、PK-16、PK-27〜PK-29、V-45、V-58 |
| [FR-16 プロジェクトと仮想環境の優先](requirements/functional.md#fr-16-プロジェクトと仮想環境の優先) | DEC-34・DEC-48・DEC-49・DEC-84、05 §4、06 §4、12 §3.3・7.3 | S-16、I-09（末尾の区切り有無を含む）、I-11、PK-04、PK-10 |
| [FR-17 子プロセスへの設定の引き継ぎ](requirements/functional.md#fr-17-子プロセスへの設定の引き継ぎ) | 03 §3、04 §4、05 §4 | S-17、P0-9、PK-03、PK-13 |
| [FR-18 追加コマンドによる上書きの防止](requirements/functional.md#fr-18-追加コマンドによる上書きの防止) | DEC-74、04 §4、05 §10.3、06 §8、12 §3.8 | S-20、PK-18、PK-29 |
| [FR-19 VS Code での利用](requirements/functional.md#fr-19-vs-code-での利用) | 12 §4・6 | VC-01〜VC-15、V-35 |
| [FR-20 ツール別の前提と準備](requirements/functional.md#fr-20-ツール別の前提と準備) | 04 §7、07 §4.9、13 §3〜7 | PK-21、PK-22、I-07、V-36、V-54 |
| [FR-21 ルートの選択](requirements/functional.md#fr-21-ルートの選択) | 03 §2、06 §1・4.6、13 §3.1 | S-13、I-12、I-18、V-38 |
| [FR-22 一行での導入と失敗時の復元](requirements/functional.md#fr-22-一行での導入と失敗時の復元) | 06 §1・11.5 | I-18、I-19、V-06、V-40 |
| [FR-23 利用可否と次の操作の案内](requirements/functional.md#fr-23-利用可否と次の操作の案内) | DEC-82、04 §3・5・7、06 §2.5 | 未設定時の表示、`version` の 3 行、I-15、ロードマップ §5・6 |
| [FR-24 おすすめの版の選択](requirements/functional.md#fr-24-おすすめの版の選択) | 03 §7.5、04 §2・3、07 §4 | ロードマップ §5・6、V-42 |
| [FR-25 ツール単位の初期化](requirements/functional.md#fr-25-ツール単位の初期化) | 04 §3 | PK-29、ロードマップ §6 |
| [FR-26 症状から引ける説明書](requirements/functional.md#fr-26-症状から引ける説明書) | 01 §4、13 §9 | PK-22、ロードマップ §6〜8 |
| [FR-27 パッケージ管理コマンド自身の更新](requirements/functional.md#fr-27-パッケージ管理コマンド自身の更新) | 08 の node・python、12 §3.7・5 | PK-20、PK-23、PK-24、V-17、V-45 |
| [FR-28 日本語の出力とコンソールの復元](requirements/functional.md#fr-28-日本語の出力とコンソールの復元) | 04 §4・7、05 §6.4、08 各ツール、13 §3.5 | S-22、S-23、PK-25、PK-26 |
| [FR-29 外部の Node.js 系ツールとの共存](requirements/functional.md#fr-29-外部の-nodejs-系ツールとの共存) | DEC-72、08 §4・5・7、12 §3.8・5 | PK-23、PK-29、PK-30、V-56〜V-59、V-60 |
| [FR-30 CLI の info オプション](requirements/functional.md#fr-30-cli-の-info-オプション) | DEC-77・DEC-78・DEC-81・DEC-83、FR-32、04 §5・7 | 標準出力の 6 項目、設定エラー時の注意、タグの有無、全文の照合、終了コード |
| [FR-31 GUI の About ウィンドウ](requirements/functional.md#fr-31-gui-の-about-ウィンドウ) | DEC-77・DEC-78・DEC-83、FR-32、09 §4 の画面構成 | 右端からの起動、アプリアイコン、共通項目、TextBox の全文、V-19 |
| [FR-32 第三者ライセンスの自動生成と取り込み](requirements/functional.md#fr-32-第三者ライセンスの自動生成と取り込み) | DEC-79・DEC-80・DEC-83 | 配布物ごとの依存の追加・削除、開発専用依存の除外、失敗時のビルド停止 |
| [FR-33 キャッシュと一時ファイルの削除](requirements/functional.md#fr-33-キャッシュと一時ファイルの削除) | 03 §7.5・8、04 §5、08 §4、DEC-72 | ロードマップ §6、削除範囲、使用中の残留件数、V-60 |
| [FR-34 シェルの入力補完](requirements/functional.md#fr-34-シェルの入力補完) | 04 §5、06 §2 | ロードマップ §7・8、対応シェルの候補と未対応時の終了コード |
| [FR-35 GUI での環境管理](requirements/functional.md#fr-35-gui-での環境管理) | 09 §1・3〜7、FR-14・31 | ロードマップ §8、5 画面と CLI の照合、取り消し、同時実行、V-19 |
| [NFR-01 常設変更の限定](requirements/nonfunctional.md#nfr-01-常設変更の限定) | 01 §7、06 §2〜5 | I-01、I-02、I-04、I-13、I-14、I-21 |
| [NFR-02 取り消し可能性](requirements/nonfunctional.md#nfr-02-取り消し可能性) | 06 §6、08 §7 | I-03、I-16、I-17、I-19、V-18 |
| [NFR-03 shim の起動性能](requirements/nonfunctional.md#nfr-03-shim-の起動性能) | 05 §11、10 §4、DEC-75・DEC-76 | P0-2、S-15、V-01 |
| [NFR-04 shim の透過性](requirements/nonfunctional.md#nfr-04-shim-の透過性) | 05 §4・6・9・12・13 | S-01〜S-07、S-12、S-16、S-19、S-24、P0-6 |
| [NFR-05 非対話での実行](requirements/nonfunctional.md#nfr-05-非対話での実行) | 03 §10・11、04 §2〜5・7・9、06 §1 | JSON の出力先・項目と終了コード、I-05、I-18、V-51 |
| [NFR-06 通信の限定](requirements/nonfunctional.md#nfr-06-通信の限定) | 01 §7、03 §5・7.5・12、04 §3・5 | S-09、ロードマップ §9 |
| [NFR-07 外部プログラムへの依存の制限](requirements/nonfunctional.md#nfr-07-外部プログラムへの依存の制限) | 03 §5・9、06 §1、07 §4.5 | FR-30、ロードマップ §5・8、I-19 |
| [NFR-08 失敗時に再試行できる更新](requirements/nonfunctional.md#nfr-08-失敗時に再試行できる更新) | 03 §5・8、04 §5・6、05 §10 | P0-3、S-11、ロードマップ §8、I-18、V-02 |
| [NFR-09 外部回線なしでの自動検証](requirements/nonfunctional.md#nfr-09-外部回線なしでの自動検証) | 10 §9 | ロードマップ §9、I-01〜I-05、S-09 |
