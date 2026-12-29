<img src="assets/icon.png" alt="AnyVer アイコン" width="96">

# AnyVer
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux-0078D4)
![Language](https://img.shields.io/badge/language-Go-00ADD8)
![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

AnyVer は、Node.js、Python、Go などの開発ツールを複数バージョン導入し、プロジェクトごとに使い分けるためのコマンドラインツールです。

## 主な機能

以下の機能は準備中です。

- 指定したバージョンの開発ツールをインストールし、同じ PC で使い分ける。
- ユーザー全体の既定バージョンを設定し、プロジェクトごとに `.anyver` ファイルで上書きする。
- コマンドを実行するたびに、現在のフォルダーに合ったバージョンを自動で選ぶ。
- 現在使われるバージョンを確認し、PATH の競合などを診断する。

## 開発状況

現在は設計段階です。CLI 本体と初回リリースは準備中です。

## 動作環境

Windows 11（x64）向けを先に開発します。Ubuntu 24.04 LTS 以降（x64）への対応も予定しています。

## インストール方法

準備中です。初回リリースでは、Windows 向けの配布物と PowerShell のインストールスクリプトを公開する予定です。

## 基本的な使い方

CLI は準備中です。以下は公開後の操作イメージです。

| やりたいこと | コマンド |
| --- | --- |
| Python を導入し、ユーザー全体で使う | `anyver use python` |
| 現在のプロジェクトだけで Node.js のバージョンを指定する | `anyver use -l node 22.11.0` |
| 現在のフォルダーで有効なバージョンを確認する | `anyver current` |

## ドキュメント

- [設計資料の索引](docs/idea/README.md)
- [CLI の仕様](docs/idea/04-cli.md)
- [開発ロードマップ](docs/idea/10-roadmap.md)

## 開発方法

ビルドとテストの手順は準備中です。Go 1.26 以上を前提とし、予定のコマンドは [開発ガイド](AGENTS.md#ビルド起動テスト) に記載しています。

簡略化した Git Flow を採用しています。通常の作業ブランチは `develop/next` から作成し、PR のマージ先も `develop/next` にします。通常のリリースは `develop/next` から `main` に PR を出します。評価用ブランチと緊急修正の手順は [ブランチ運用](AGENTS.md#ブランチ運用) を参照してください。

## ライセンス

[MIT License](LICENSE)
