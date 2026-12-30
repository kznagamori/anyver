# 要求 ID 対応表

[仕様書索引](README.md) ／ [保留事項と影響範囲](README.md#保留事項) ／ [要求本文と既存資料](#要求本文と既存資料)

## 要求・実装・表示・テスト

直接関係する仕様項目を示す。共通の操作は DS-05〜08、GUI は DS-39・40 と UI-01 も適用する。画面別に呼び出す処理は DS-40 からたどれる。表示欄は GUI で対応する部分のみを示し、CLI 出力・サービス応答は実装欄に含める。「対象外」は対応する独立した画面・操作がない場合、「未作成」は仕様項目が必要でまだ採番していない場合。テスト仕様は全件未作成で、既存の検証番号は下表に分けて維持する。

| 要求 ID | 実装 ID | 表示 ID | テスト ID |
| --- | --- | --- | --- |
| FR-01 | [DS-07](design/foundation.md#ds-07-排他と公開順)、[DS-10](design/cli.md#ds-10-コマンド引数の版確定)、[DS-12](design/cli.md#ds-12-一覧と機械出力)、[DS-15](design/install.md#ds-15-マニフェストの読み込み)、[DS-16](design/install.md#ds-16-配布一覧とキャッシュ)、[DS-17](design/install.md#ds-17-通信と検証)、[DS-18](design/install.md#ds-18-導入の確定)、[DS-21](design/runtime.md#ds-21-コマンドの解決と失敗)、[DS-26](design/runtime.md#ds-26-再走査)、[DS-27](design/runtime.md#ds-27-衝突判定と公開)、[DS-35](design/ecosystem.md#ds-35-ツール固有の準備) | [UI-02](ui/gui.md#ui-02-ホーム)、[UI-03](ui/gui.md#ui-03-ツール)、[UI-04](ui/gui.md#ui-04-プロジェクト) | 未作成 |
| FR-02 | [DS-09](design/cli.md#ds-09-設定と解決元)、[DS-10](design/cli.md#ds-10-コマンド引数の版確定)、[DS-12](design/cli.md#ds-12-一覧と機械出力)、[DS-16](design/install.md#ds-16-配布一覧とキャッシュ)、[DS-35](design/ecosystem.md#ds-35-ツール固有の準備) | [UI-03](ui/gui.md#ui-03-ツール) | 未作成 |
| FR-03 | [DS-07](design/foundation.md#ds-07-排他と公開順)、[DS-09](design/cli.md#ds-09-設定と解決元)、[DS-10](design/cli.md#ds-10-コマンド引数の版確定)、[DS-11](design/cli.md#ds-11-選択の保存と解除)、[DS-12](design/cli.md#ds-12-一覧と機械出力)、[DS-18](design/install.md#ds-18-導入の確定) | [UI-02](ui/gui.md#ui-02-ホーム)、[UI-03](ui/gui.md#ui-03-ツール)、[UI-04](ui/gui.md#ui-04-プロジェクト) | 未作成 |
| FR-04 | [DS-09](design/cli.md#ds-09-設定と解決元)、[DS-12](design/cli.md#ds-12-一覧と機械出力)、[DS-21](design/runtime.md#ds-21-コマンドの解決と失敗)、[DS-22](design/runtime.md#ds-22-子環境と継承)、[DS-23](design/runtime.md#ds-23-一回限りの実行) | [UI-02](ui/gui.md#ui-02-ホーム)、[UI-04](ui/gui.md#ui-04-プロジェクト) | 未作成 |
| FR-05 | [DS-09](design/cli.md#ds-09-設定と解決元)、[DS-12](design/cli.md#ds-12-一覧と機械出力)、[DS-21](design/runtime.md#ds-21-コマンドの解決と失敗)、[DS-22](design/runtime.md#ds-22-子環境と継承)、[DS-27](design/runtime.md#ds-27-衝突判定と公開)、[DS-37](design/ecosystem.md#ds-37-vs-code-と子プロセス) | [UI-02](ui/gui.md#ui-02-ホーム)、[UI-04](ui/gui.md#ui-04-プロジェクト) | 未作成 |
| FR-06 | [DS-09](design/cli.md#ds-09-設定と解決元)、[DS-21](design/runtime.md#ds-21-コマンドの解決と失敗)、[DS-22](design/runtime.md#ds-22-子環境と継承)、[DS-25](design/runtime.md#ds-25-プロセスと文字コード) | 対象外 | 未作成 |
| FR-07 | [DS-06](design/foundation.md#ds-06-ルートと保存形式)、[DS-12](design/cli.md#ds-12-一覧と機械出力)、[DS-18](design/install.md#ds-18-導入の確定)、[DS-21](design/runtime.md#ds-21-コマンドの解決と失敗) | [UI-02](ui/gui.md#ui-02-ホーム)、[UI-05](ui/gui.md#ui-05-診断) | 未作成 |
| FR-08 | [DS-09](design/cli.md#ds-09-設定と解決元)、[DS-12](design/cli.md#ds-12-一覧と機械出力)、[DS-22](design/runtime.md#ds-22-子環境と継承)、[DS-23](design/runtime.md#ds-23-一回限りの実行)、[DS-24](design/runtime.md#ds-24-シェル用の環境出力)、[DS-35](design/ecosystem.md#ds-35-ツール固有の準備) | 対象外 | 未作成 |
| FR-09 | [DS-06](design/foundation.md#ds-06-ルートと保存形式)、[DS-07](design/foundation.md#ds-07-排他と公開順)、[DS-23](design/runtime.md#ds-23-一回限りの実行)、[DS-25](design/runtime.md#ds-25-プロセスと文字コード)、[DS-26](design/runtime.md#ds-26-再走査)、[DS-27](design/runtime.md#ds-27-衝突判定と公開) | 対象外 | 未作成 |
| FR-10 | [DS-07](design/foundation.md#ds-07-排他と公開順)、[DS-08](design/cli.md#ds-08-引数と応答)、[DS-27](design/runtime.md#ds-27-衝突判定と公開)、[DS-30](design/integration.md#ds-30-組み込みと台帳)、[DS-31](design/integration.md#ds-31-path-とプロファイル)、[DS-32](design/integration.md#ds-32-取消と撤去) | [UI-05](ui/gui.md#ui-05-診断) | 未作成 |
| FR-11 | [DS-09](design/cli.md#ds-09-設定と解決元)、[DS-12](design/cli.md#ds-12-一覧と機械出力)、[DS-13](design/cli.md#ds-13-利用状態とアプリ情報)、[DS-29](design/integration.md#ds-29-ルート選択と導入)、[DS-30](design/integration.md#ds-30-組み込みと台帳)、[DS-31](design/integration.md#ds-31-path-とプロファイル)、[DS-33](design/integration.md#ds-33-診断) | [UI-05](ui/gui.md#ui-05-診断) | 未作成 |
| FR-12 | [DS-12](design/cli.md#ds-12-一覧と機械出力)、[DS-15](design/install.md#ds-15-マニフェストの読み込み)、[DS-18](design/install.md#ds-18-導入の確定)、[DS-33](design/integration.md#ds-33-診断) | [UI-03](ui/gui.md#ui-03-ツール)、[UI-05](ui/gui.md#ui-05-診断) | 未作成 |
| FR-13 | [DS-08](design/cli.md#ds-08-引数と応答)、[DS-09](design/cli.md#ds-09-設定と解決元)、[DS-21](design/runtime.md#ds-21-コマンドの解決と失敗)、[DS-35](design/ecosystem.md#ds-35-ツール固有の準備)、[DS-39](design/gui.md#ds-39-起動と呼出境界) | [UI-01](ui/gui.md#ui-01-共通操作と状態)、[UI-06](ui/gui.md#ui-06-設定) | 未作成 |
| FR-14 | [DS-01](design/foundation.md#ds-01-構成と依存)、[DS-04](design/foundation.md#ds-04-自動検証)、[DS-05](design/foundation.md#ds-05-共通サービス)、[DS-09](design/cli.md#ds-09-設定と解決元)、[DS-18](design/install.md#ds-18-導入の確定)、[DS-39](design/gui.md#ds-39-起動と呼出境界)、[DS-40](design/gui.md#ds-40-画面別の要求と応答) | [UI-01](ui/gui.md#ui-01-共通操作と状態) | 未作成 |
| FR-15 | [DS-21](design/runtime.md#ds-21-コマンドの解決と失敗)、[DS-23](design/runtime.md#ds-23-一回限りの実行)、[DS-26](design/runtime.md#ds-26-再走査)、[DS-27](design/runtime.md#ds-27-衝突判定と公開)、[DS-35](design/ecosystem.md#ds-35-ツール固有の準備)、[DS-36](design/ecosystem.md#ds-36-追加コマンドと自己更新)、[DS-38](design/ecosystem.md#ds-38-説明書と復旧案内) | 対象外 | 未作成 |
| FR-16 | [DS-22](design/runtime.md#ds-22-子環境と継承)、[DS-23](design/runtime.md#ds-23-一回限りの実行)、[DS-24](design/runtime.md#ds-24-シェル用の環境出力)、[DS-31](design/integration.md#ds-31-path-とプロファイル)、[DS-37](design/ecosystem.md#ds-37-vs-code-と子プロセス)、[DS-38](design/ecosystem.md#ds-38-説明書と復旧案内) | 対象外 | 未作成 |
| FR-17 | [DS-09](design/cli.md#ds-09-設定と解決元)、[DS-21](design/runtime.md#ds-21-コマンドの解決と失敗)、[DS-22](design/runtime.md#ds-22-子環境と継承)、[DS-23](design/runtime.md#ds-23-一回限りの実行)、[DS-24](design/runtime.md#ds-24-シェル用の環境出力) | 対象外 | 未作成 |
| FR-18 | [DS-21](design/runtime.md#ds-21-コマンドの解決と失敗)、[DS-23](design/runtime.md#ds-23-一回限りの実行)、[DS-24](design/runtime.md#ds-24-シェル用の環境出力)、[DS-26](design/runtime.md#ds-26-再走査)、[DS-27](design/runtime.md#ds-27-衝突判定と公開)、[DS-33](design/integration.md#ds-33-診断) | [UI-05](ui/gui.md#ui-05-診断) | 未作成 |
| FR-19 | [DS-21](design/runtime.md#ds-21-コマンドの解決と失敗)、[DS-22](design/runtime.md#ds-22-子環境と継承)、[DS-23](design/runtime.md#ds-23-一回限りの実行)、[DS-27](design/runtime.md#ds-27-衝突判定と公開)、[DS-33](design/integration.md#ds-33-診断)、[DS-37](design/ecosystem.md#ds-37-vs-code-と子プロセス)、[DS-38](design/ecosystem.md#ds-38-説明書と復旧案内) | 対象外 | 未作成 |
| FR-20 | [DS-08](design/cli.md#ds-08-引数と応答)、[DS-09](design/cli.md#ds-09-設定と解決元)、[DS-15](design/install.md#ds-15-マニフェストの読み込み)、[DS-18](design/install.md#ds-18-導入の確定)、[DS-26](design/runtime.md#ds-26-再走査)、[DS-33](design/integration.md#ds-33-診断)、[DS-35](design/ecosystem.md#ds-35-ツール固有の準備)、[DS-38](design/ecosystem.md#ds-38-説明書と復旧案内) | [UI-02](ui/gui.md#ui-02-ホーム)、[UI-03](ui/gui.md#ui-03-ツール)、[UI-04](ui/gui.md#ui-04-プロジェクト)、[UI-05](ui/gui.md#ui-05-診断) | 未作成 |
| FR-21 | [DS-18](design/install.md#ds-18-導入の確定)、[DS-29](design/integration.md#ds-29-ルート選択と導入)、[DS-30](design/integration.md#ds-30-組み込みと台帳)、[DS-31](design/integration.md#ds-31-path-とプロファイル)、[DS-33](design/integration.md#ds-33-診断) | [UI-05](ui/gui.md#ui-05-診断) | 未作成 |
| FR-22 | [DS-02](design/foundation.md#ds-02-ビルドと配布)、[DS-17](design/install.md#ds-17-通信と検証)、[DS-29](design/integration.md#ds-29-ルート選択と導入)、[DS-30](design/integration.md#ds-30-組み込みと台帳)、[DS-31](design/integration.md#ds-31-path-とプロファイル)、[DS-32](design/integration.md#ds-32-取消と撤去)、[DS-33](design/integration.md#ds-33-診断)、[DS-34](design/integration.md#ds-34-本体更新) | [UI-05](ui/gui.md#ui-05-診断) | 未作成 |
| FR-23 | [DS-09](design/cli.md#ds-09-設定と解決元)、[DS-11](design/cli.md#ds-11-選択の保存と解除)、[DS-13](design/cli.md#ds-13-利用状態とアプリ情報)、[DS-18](design/install.md#ds-18-導入の確定)、[DS-30](design/integration.md#ds-30-組み込みと台帳)、[DS-33](design/integration.md#ds-33-診断)、[DS-40](design/gui.md#ds-40-画面別の要求と応答) | [UI-06](ui/gui.md#ui-06-設定) | 未作成 |
| FR-24 | [DS-10](design/cli.md#ds-10-コマンド引数の版確定)、[DS-11](design/cli.md#ds-11-選択の保存と解除)、[DS-15](design/install.md#ds-15-マニフェストの読み込み)、[DS-16](design/install.md#ds-16-配布一覧とキャッシュ)、[DS-18](design/install.md#ds-18-導入の確定)、[DS-35](design/ecosystem.md#ds-35-ツール固有の準備) | [UI-03](ui/gui.md#ui-03-ツール) | 未作成 |
| FR-25 | [DS-07](design/foundation.md#ds-07-排他と公開順)、[DS-08](design/cli.md#ds-08-引数と応答)、[DS-11](design/cli.md#ds-11-選択の保存と解除)、[DS-12](design/cli.md#ds-12-一覧と機械出力)、[DS-19](design/install.md#ds-19-ツール削除)、[DS-27](design/runtime.md#ds-27-衝突判定と公開) | [UI-03](ui/gui.md#ui-03-ツール) | 未作成 |
| FR-26 | [DS-33](design/integration.md#ds-33-診断)、[DS-35](design/ecosystem.md#ds-35-ツール固有の準備)、[DS-38](design/ecosystem.md#ds-38-説明書と復旧案内) | 対象外 | 未作成 |
| FR-27 | [DS-26](design/runtime.md#ds-26-再走査)、[DS-35](design/ecosystem.md#ds-35-ツール固有の準備)、[DS-36](design/ecosystem.md#ds-36-追加コマンドと自己更新)、[DS-38](design/ecosystem.md#ds-38-説明書と復旧案内) | 対象外 | 未作成 |
| FR-28 | [DS-23](design/runtime.md#ds-23-一回限りの実行)、[DS-25](design/runtime.md#ds-25-プロセスと文字コード)、[DS-26](design/runtime.md#ds-26-再走査)、[DS-35](design/ecosystem.md#ds-35-ツール固有の準備) | 対象外 | 未作成 |
| FR-29 | [DS-11](design/cli.md#ds-11-選択の保存と解除)、[DS-19](design/install.md#ds-19-ツール削除)、[DS-21](design/runtime.md#ds-21-コマンドの解決と失敗)、[DS-27](design/runtime.md#ds-27-衝突判定と公開)、[DS-30](design/integration.md#ds-30-組み込みと台帳)、[DS-31](design/integration.md#ds-31-path-とプロファイル)、[DS-33](design/integration.md#ds-33-診断)、[DS-36](design/ecosystem.md#ds-36-追加コマンドと自己更新)、[DS-38](design/ecosystem.md#ds-38-説明書と復旧案内) | [UI-05](ui/gui.md#ui-05-診断) | 未作成 |
| FR-30 | [DS-02](design/foundation.md#ds-02-ビルドと配布)、[DS-03](design/foundation.md#ds-03-第三者ライセンス)、[DS-09](design/cli.md#ds-09-設定と解決元)、[DS-13](design/cli.md#ds-13-利用状態とアプリ情報) | 対象外 | 未作成 |
| FR-31 | [DS-01](design/foundation.md#ds-01-構成と依存)、[DS-02](design/foundation.md#ds-02-ビルドと配布)、[DS-03](design/foundation.md#ds-03-第三者ライセンス)、[DS-04](design/foundation.md#ds-04-自動検証)、[DS-13](design/cli.md#ds-13-利用状態とアプリ情報)、[DS-34](design/integration.md#ds-34-本体更新)、[DS-39](design/gui.md#ds-39-起動と呼出境界)、[DS-40](design/gui.md#ds-40-画面別の要求と応答) | [UI-01](ui/gui.md#ui-01-共通操作と状態)、[UI-07](ui/gui.md#ui-07-about) | 未作成 |
| FR-32 | [DS-02](design/foundation.md#ds-02-ビルドと配布)、[DS-03](design/foundation.md#ds-03-第三者ライセンス)、[DS-13](design/cli.md#ds-13-利用状態とアプリ情報)、[DS-39](design/gui.md#ds-39-起動と呼出境界)、[DS-40](design/gui.md#ds-40-画面別の要求と応答) | [UI-07](ui/gui.md#ui-07-about) | 未作成 |
| FR-33 | [DS-07](design/foundation.md#ds-07-排他と公開順)、[DS-20](design/install.md#ds-20-キャッシュ清掃)、[DS-36](design/ecosystem.md#ds-36-追加コマンドと自己更新)、[DS-40](design/gui.md#ds-40-画面別の要求と応答) | [UI-06](ui/gui.md#ui-06-設定) | 未作成 |
| FR-34 | [DS-14](design/cli.md#ds-14-入力補完)、[DS-31](design/integration.md#ds-31-path-とプロファイル) | 対象外 | 未作成 |
| FR-35 | [DS-01](design/foundation.md#ds-01-構成と依存)、[DS-02](design/foundation.md#ds-02-ビルドと配布)、[DS-04](design/foundation.md#ds-04-自動検証)、[DS-05](design/foundation.md#ds-05-共通サービス)、[DS-07](design/foundation.md#ds-07-排他と公開順)、[DS-09](design/cli.md#ds-09-設定と解決元)、[DS-11](design/cli.md#ds-11-選択の保存と解除)、[DS-12](design/cli.md#ds-12-一覧と機械出力)、[DS-13](design/cli.md#ds-13-利用状態とアプリ情報)、[DS-16](design/install.md#ds-16-配布一覧とキャッシュ)、[DS-18](design/install.md#ds-18-導入の確定)、[DS-19](design/install.md#ds-19-ツール削除)、[DS-20](design/install.md#ds-20-キャッシュ清掃)、[DS-27](design/runtime.md#ds-27-衝突判定と公開)、[DS-30](design/integration.md#ds-30-組み込みと台帳)、[DS-31](design/integration.md#ds-31-path-とプロファイル)、[DS-32](design/integration.md#ds-32-取消と撤去)、[DS-33](design/integration.md#ds-33-診断)、[DS-34](design/integration.md#ds-34-本体更新)、[DS-39](design/gui.md#ds-39-起動と呼出境界)、[DS-40](design/gui.md#ds-40-画面別の要求と応答) | [UI-01](ui/gui.md#ui-01-共通操作と状態)、[UI-02](ui/gui.md#ui-02-ホーム)、[UI-03](ui/gui.md#ui-03-ツール)、[UI-04](ui/gui.md#ui-04-プロジェクト)、[UI-05](ui/gui.md#ui-05-診断)、[UI-06](ui/gui.md#ui-06-設定) | 未作成 |
| NFR-01 | [DS-27](design/runtime.md#ds-27-衝突判定と公開)、[DS-29](design/integration.md#ds-29-ルート選択と導入)、[DS-30](design/integration.md#ds-30-組み込みと台帳)、[DS-31](design/integration.md#ds-31-path-とプロファイル)、[DS-39](design/gui.md#ds-39-起動と呼出境界) | [UI-01](ui/gui.md#ui-01-共通操作と状態)、[UI-05](ui/gui.md#ui-05-診断) | 未作成 |
| NFR-02 | [DS-29](design/integration.md#ds-29-ルート選択と導入)、[DS-30](design/integration.md#ds-30-組み込みと台帳)、[DS-31](design/integration.md#ds-31-path-とプロファイル)、[DS-32](design/integration.md#ds-32-取消と撤去)、[DS-38](design/ecosystem.md#ds-38-説明書と復旧案内) | [UI-05](ui/gui.md#ui-05-診断) | 未作成 |
| NFR-03 | [DS-01](design/foundation.md#ds-01-構成と依存)、[DS-28](design/runtime.md#ds-28-起動性能の検証点) | 対象外 | 未作成 |
| NFR-04 | [DS-21](design/runtime.md#ds-21-コマンドの解決と失敗)、[DS-22](design/runtime.md#ds-22-子環境と継承)、[DS-25](design/runtime.md#ds-25-プロセスと文字コード)、[DS-26](design/runtime.md#ds-26-再走査) | 対象外 | 未作成 |
| NFR-05 | [DS-07](design/foundation.md#ds-07-排他と公開順)、[DS-08](design/cli.md#ds-08-引数と応答)、[DS-12](design/cli.md#ds-12-一覧と機械出力)、[DS-19](design/install.md#ds-19-ツール削除)、[DS-29](design/integration.md#ds-29-ルート選択と導入)、[DS-30](design/integration.md#ds-30-組み込みと台帳)、[DS-32](design/integration.md#ds-32-取消と撤去) | 対象外 | 未作成 |
| NFR-06 | [DS-10](design/cli.md#ds-10-コマンド引数の版確定)、[DS-12](design/cli.md#ds-12-一覧と機械出力)、[DS-15](design/install.md#ds-15-マニフェストの読み込み)、[DS-16](design/install.md#ds-16-配布一覧とキャッシュ)、[DS-17](design/install.md#ds-17-通信と検証)、[DS-18](design/install.md#ds-18-導入の確定)、[DS-21](design/runtime.md#ds-21-コマンドの解決と失敗)、[DS-33](design/integration.md#ds-33-診断)、[DS-34](design/integration.md#ds-34-本体更新) | [UI-02](ui/gui.md#ui-02-ホーム)、[UI-03](ui/gui.md#ui-03-ツール)、[UI-04](ui/gui.md#ui-04-プロジェクト) | 未作成 |
| NFR-07 | [DS-01](design/foundation.md#ds-01-構成と依存)、[DS-02](design/foundation.md#ds-02-ビルドと配布)、[DS-03](design/foundation.md#ds-03-第三者ライセンス)、[DS-13](design/cli.md#ds-13-利用状態とアプリ情報)、[DS-17](design/install.md#ds-17-通信と検証)、[DS-18](design/install.md#ds-18-導入の確定)、[DS-29](design/integration.md#ds-29-ルート選択と導入)、[DS-30](design/integration.md#ds-30-組み込みと台帳)、[DS-31](design/integration.md#ds-31-path-とプロファイル)、[DS-35](design/ecosystem.md#ds-35-ツール固有の準備) | 対象外 | 未作成 |
| NFR-08 | [DS-02](design/foundation.md#ds-02-ビルドと配布)、[DS-04](design/foundation.md#ds-04-自動検証)、[DS-06](design/foundation.md#ds-06-ルートと保存形式)、[DS-07](design/foundation.md#ds-07-排他と公開順)、[DS-11](design/cli.md#ds-11-選択の保存と解除)、[DS-17](design/install.md#ds-17-通信と検証)、[DS-18](design/install.md#ds-18-導入の確定)、[DS-19](design/install.md#ds-19-ツール削除)、[DS-20](design/install.md#ds-20-キャッシュ清掃)、[DS-26](design/runtime.md#ds-26-再走査)、[DS-27](design/runtime.md#ds-27-衝突判定と公開)、[DS-34](design/integration.md#ds-34-本体更新)、[DS-39](design/gui.md#ds-39-起動と呼出境界)、[DS-40](design/gui.md#ds-40-画面別の要求と応答) | [UI-01](ui/gui.md#ui-01-共通操作と状態)、[UI-06](ui/gui.md#ui-06-設定)、[UI-07](ui/gui.md#ui-07-about) | 未作成 |
| NFR-09 | [DS-02](design/foundation.md#ds-02-ビルドと配布)、[DS-04](design/foundation.md#ds-04-自動検証)、[DS-17](design/install.md#ds-17-通信と検証)、[DS-29](design/integration.md#ds-29-ルート選択と導入) | 対象外 | 未作成 |

## 要求本文と既存資料

要求のリンク先に受け入れ条件を示す。右欄は実施結果を表さない。結合・GUI 検証は DEC-85・87、ビルドと GUI 配置は DEC-86・88、FR-21・22 の権限制限失敗時は DEC-89、CLI と GUI の版が異なる場合は DEC-90 を適用する。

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
