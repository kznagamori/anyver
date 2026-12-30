# 単体テスト　shim・子環境・再走査

[実行条件と後処理](README.md) ／ [要求 ID 対応表](../traceability.md)

## UT-47

**対象　共有コマンド（正常）**　FR-05・FR-15・DS-09・DS-21

| 前提 | 入力 | 手順 | 期待結果 | 後処理 |
| --- | --- | --- | --- | --- |
| node 1.0 と 2.0 は導入済み、共有にだけ foo がある | 親指定 1.0、子指定 2.0 | 親と子で foo の起動先と版を解決 | 両方とも同じ共有 foo、適用版は親で 1.0、子で 2.0 | 起動記録と模擬環境を破棄 |

## UT-48

**対象　素通し（正常）**　FR-06・FR-29・DS-21・DS-22

| 前提 | 入力 | 手順 | 期待結果 | 後処理 |
| --- | --- | --- | --- | --- |
| Windows、索引に node あり、node は未設定または system、PATH は shims、shims、外部 E の順 | E に node.cmd と node.exe、継承 go=1.0 | which node と shim を個別に要求 | which は E の node.exe の絶対パスで 0、shim は同じ実体を1回だけ起動、PATH と継承は不変、ANYVER_SHIM_SKIP に自分の shims が1件 | 起動記録と模擬環境を破棄 |

## UT-49

**対象　未導入（異常）**　FR-07・FR-13・NFR-06・NFR-09・DS-12・DS-21

| 前提 | 入力 | 手順 | 期待結果 | 後処理 |
| --- | --- | --- | --- | --- |
| node 2.0 を全体指定、1.0 と外部 node あり | 2.0 の記録なし | shim、current、which の結果を比較 | E2、shim は 126、current は missing で 4、which は stdout 空で 4。2.0・全体指定・install を案内し起動・通信ゼロ | 起動記録と模擬環境を破棄 |

## UT-50

**対象　破損記録（異常）**　FR-07・FR-13・DS-06・DS-21

| 前提 | 入力 | 手順 | 期待結果 | 後処理 |
| --- | --- | --- | --- | --- |
| node 2.0 指定、外部 node と正常な索引あり | 2.0 の記録が不正 JSON | shim と which を比較し、正常な版記録と実体に戻して再度要求 | E1、shim は 126、which は stdout 空で 1。記録パス・reshim・再導入を案内し起動ゼロ。復旧後は管理版 2.0 を選び shim だけが起動 | 起動記録と模擬環境を破棄 |

## UT-51

**対象　外部候補なし（境界）**　FR-06・FR-13・DS-21

| 前提 | 入力 | 手順 | 期待結果 | 後処理 |
| --- | --- | --- | --- | --- |
| 索引に node あり、node は環境変数で system | PATH に自分の shims のみ | shim と which node を要求 | which は stdout 空で 3。shim は E4、127、環境変数の解除を案内し再帰起動なし | 起動記録と模擬環境を破棄 |
| 索引の node 候補は node だけ、未設定 | 外部候補なし | shim と which を照合 | E4、127、use node を案内。which は stdout 空で 3 | 共通後処理 |

## UT-52

**対象　Python 子環境（正常）**　FR-08・FR-20・DS-22・DS-35

| 前提 | 入力 | 手順 | 期待結果 | 後処理 |
| --- | --- | --- | --- | --- |
| Windows、管理版 python、親の PYTHONHOME=old | PATH に shims なし | 子環境を取得 | PYTHONHOME なし、PYTHONIOENCODING=utf-8、PYTHONUSERBASE はルートの data/python/userbase。PATH 先頭は shims、親は不変 | 起動記録と模擬環境を破棄 |

## UT-53

**対象　継承の合成（正常）**　FR-17・FR-04・DS-09・DS-21・DS-22・DS-23

| 前提 | 入力 | 手順 | 期待結果 | 後処理 |
| --- | --- | --- | --- | --- |
| 親から node=1.0;bad;go=2.0、全体 python 3.0 | 直下 node 4.0、環境で node 5.0 | 導入済み node 5.0 の子へ渡す ANYVER_INHERIT を読む | go=2.0;node=4.0 のみ。環境指定と全体行は混入しない | 起動記録と模擬環境を破棄 |
| 全体 node 1.0、A 直下 2.0、B 直下 3.0、各版導入済み | A の管理 shim と exec が子に渡す環境 | 各子の環境で設定のない別ツリーと B から shim を直接解決。継承なしでも別ツリーで解決 | 子は順に 2.0/inherit、3.0/project。独立時は 1.0/global | 共通後処理 |

## UT-54

**対象　PATH 順序（正常）**　FR-08・FR-16・DS-23・DS-24

| 前提 | 入力 | 手順 | 期待結果 | 後処理 |
| --- | --- | --- | --- | --- |
| 有効な go と node の版別 bin は G と N、node 共有は S | 元 PATH は仮想環境 V、shims、外部 E | env --json の配列と完成 PATH を読む | path_dirs は G,N,S、path は V,G,N,S,shims,E の順。継承値出力と子起動なし | 起動記録と模擬環境を破棄 |

## UT-55

**対象　一時指定と重複拒否**　FR-04・FR-08・DS-08・DS-09・DS-10・DS-23・DS-25

| 前提 | 入力 | 手順 | 期待結果 | 後処理 |
| --- | --- | --- | --- | --- |
| 全体 node 2.0、両版導入済み、親の ANYVER_NODE_VERSION=1.0 | exec node@2.0 -- node "a b"、子は 23 | 起動要求と戻り値を採取 | 2.0 の node に引数1個 a b、子の ANYVER_NODE_VERSION=2.0、終了 23、親の上書きは 1.0、保存指定は 2.0。親での再解決は 1.0、上書きを空にした環境と別の独立環境は 2.0 | 起動記録と模擬環境を破棄 |
| node の別名は js、1.0 と 2.0 導入済み | `exec node@1.0 node@1.0 -- node`、`exec js@1.0 node@2.0 -- node` | 逆順も試し起動と親環境を監視 | 各 2、起動なし、親環境・設定不変 | 共通後処理 |

## UT-56

**対象　対象不足と対象ゼロ**　FR-08・DS-23・DS-24

| 前提 | 入力 | 手順 | 期待結果 | 後処理 |
| --- | --- | --- | --- | --- |
| 有効な node 2.0 と go 1.0 が未導入 | env --json と exec -- probe | 応答を読む | 両方 4、env は stdout 空、exec は両不足を示して起動せず、親環境不変 | 起動記録と模擬環境を破棄 |
| 設定なし、PATH に probe | exec -- probe | 子の終了を 17 に固定 | probe を1回起動し 17 | 共通後処理 |

## UT-57

**対象　起動失敗時の復元（異常）**　FR-13・FR-28・NFR-04・DS-21・DS-25

| 前提 | 入力 | 手順 | 期待結果 | 後処理 |
| --- | --- | --- | --- | --- |
| Windows、出力 CP932、対象名は console_utf8 に含む | 管理 shim、起動失敗 | 起動時と返却時のコードページを採取 | 起動時 65001、失敗後 932、入力は不変。E5 で実体パス・OS 原因と reshim・再導入を案内し 126 | 起動記録と模擬環境を破棄 |

## UT-58

**対象　子による変更（境界）**　FR-28・NFR-04・DS-25

| 前提 | 入力 | 手順 | 期待結果 | 後処理 |
| --- | --- | --- | --- | --- |
| Windows、出力 CP932、UTF-8 対象 | 子が出力を 437 に変えて 17 で終了 | shim 終了後の状態を読む | 出力は 437 のまま、終了 17 | 起動記録と模擬環境を破棄 |
| Windows、入出力 932、管理版1件 | exec -- probe | console_utf8 が probe 以外を1件含む場合と空の場合で正常終了 | 実行中の出力は順に 65001、932。入力は常に 932、終了後は両方 932 | 共通後処理 |

## UT-59

**対象　追加検出（正常）**　FR-09・FR-15・NFR-04・DS-26

| 前提 | 入力 | 手順 | 期待結果 | 後処理 |
| --- | --- | --- | --- | --- |
| node 1.0 の自動走査有効、共有先の記録時刻 0 | 子の終了値 9、共有先の時刻 1 | shim の終了処理を実行 | bin の本体に reshim node 1.0 --quiet --no-wait を1回要求、終了 9 | 起動記録と模擬環境を破棄 |
| 同じ時刻変化、子は 9 | 依頼先の完了は31秒後 | shim の返却時刻を採り、完了まで時計を進める | 30秒で 9、依頼先は停止させず31秒で完了 | 共通後処理 |

## UT-60

**対象　待機なし（境界）**　FR-09・NFR-08・DS-07・DS-23・DS-26・DS-27

| 前提 | 入力 | 手順 | 期待結果 | 後処理 |
| --- | --- | --- | --- | --- |
| ロック競合、旧索引あり | reshim --no-wait | 時計を進めず結果を読む | 即時 0、索引も shim も不変 | 起動記録と模擬環境を破棄 |
| node 1.0 有効、自動走査あり、共有時刻 1→2、foo 追加、ロック競合 | exec -- node、子は 9 | 初回後に競合解除し同じ要求、次に foo を削除し時刻 3 で再要求 | 各 9、初回は待たず旧時刻と旧索引を保持。次に foo の shim と索引項目を追加、最後に両方除去 | 共通後処理 |

## UT-61

**対象　外部優先（正常）**　FR-18・FR-29・DS-27・DS-33

| 前提 | 入力 | 手順 | 期待結果 | 後処理 |
| --- | --- | --- | --- | --- |
| Windows、foo は追加分のみ、登録 PATH の E に foo.exe | 索引の公開要求 | 公開結果と該当診断を読む | foo の shim なし、skipped に E の foo.exe、D-19 は info で同じパス | 起動記録と模擬環境を破棄 |

## UT-62

**対象　本体との重複（境界）**　FR-18・FR-27・DS-21・DS-27・DS-33・DS-36

| 前提 | 入力 | 手順 | 期待結果 | 後処理 |
| --- | --- | --- | --- | --- |
| 選択版 node の base と共有先に npm あり | 本体に npm の launch あり、guard 配置済み | 起動先と診断を取得 | 選択版の node に --require、同版の anyver-npm-guard.cjs、npm-cli.js の順で渡す。D-24 は info で共有先と使用先、npm uninstall -g npm の案内 | 起動記録と模擬環境を破棄 |

## UT-63

**対象　npm 自己更新（正常）**　FR-27・DS-36

| 前提 | 入力 | 手順 | 期待結果 | 後処理 |
| --- | --- | --- | --- | --- |
| 選択版の導入先 I、通常 prefix は共有先 | npm install -g npm@10、npm i --location=global npm | guard の判定結果を取得 | 今回だけ prefix は I、対象通知1行、引数不変、書込なし | 起動記録と模擬環境を破棄 |

## UT-64

**対象　明示した保存先（境界）**　FR-27・DS-36

| 前提 | 入力 | 手順 | 期待結果 | 後処理 |
| --- | --- | --- | --- | --- |
| 通常 prefix は共有先 | npm install -g npm@10 --prefix X | guard の判定結果を取得 | 引数と指定先 X を維持し振り分け通知なし | 起動記録と模擬環境を破棄 |
| 通常 prefix は共有先 | npm update -g npm、npm install npm、npm install -g npm-extra | 各引数で guard 判定 | 全て元の引数と prefix を保ち通知・書込なし | 共通後処理 |

## UT-65

**対象　選択版にコマンドなし（異常）**　FR-05・FR-06・FR-13・DS-21

| 前提 | 入力 | 手順 | 期待結果 | 後処理 |
| --- | --- | --- | --- | --- |
| foo は node の索引にあるが選択した 2.0 と共有先にはなく外部も空 | foo の起動と which foo | 各応答を読む | which は stdout 空で 3。shim は E3、127、node 2.0 と再導入または current を案内 | 起動記録と模擬環境を破棄 |

## UT-66

**対象　変化なし（境界）**　FR-09・DS-26

| 前提 | 入力 | 手順 | 期待結果 | 後処理 |
| --- | --- | --- | --- | --- |
| 自動走査有効、版と共有の記録時刻は各 1 | 終了時も各 1 | shim 終了処理を実行 | 再走査要求ゼロ、子の終了値 0 を保持 | 起動記録と模擬環境を破棄 |

## UT-67

**対象　索引公開失敗（異常）**　FR-09・NFR-08・DS-06・DS-26・DS-27

| 前提 | 入力 | 手順 | 期待結果 | 後処理 |
| --- | --- | --- | --- | --- |
| Windows、旧索引と旧 shim あり | shim 再作成の途中に配置失敗、復元可能 | 公開を要求し終了後を比較 | 旧索引と走査前の mtime を保持し置換途中の shim を復元。使用解除と bin/anyver reshim を案内 | 起動記録と模擬環境を破棄 |

## UT-68

**対象　Linux の環境出力（正常）**　FR-08・FR-17・DS-22・DS-24

| 前提 | 入力 | 手順 | 期待結果 | 後処理 |
| --- | --- | --- | --- | --- |
| Linux、管理版の env に X=a'b と空の Y、継承あり | env --shell bash | 出力の代入文を読む | X は `export X='a'\''b'`、Y は `unset Y`、PATH は1回、ANYVER_INHERIT なし、BOM なし LF | 起動記録と模擬環境を破棄 |

## UT-109

**対象　複数候補と外部探索**　FR-06・DS-21

| 前提 | 入力 | 手順 | 期待結果 | 後処理 |
| --- | --- | --- | --- | --- |
| foo の候補は a、b。両方 1.0 導入済みで 1.0 指定、a は別版にだけ foo あり、b は 1.0 に foo あり | 外部 E にも foo | 通常、a を system、b の 1.0 からも foo を除き索引の候補順は保った場合を個別に解決 | 順に b、E、E。a が system なら b の版記録を読まない | 共通後処理 |
| 同じ候補、a の 1.0 に foo なし、b は system | 外部なし | shim と which を比較 | shim は E4 で 127、b の設定元と対処を示す。which は stdout 空で 3 | 共通後処理 |

## UT-110

**対象　起動記録と固定引数**　FR-05・NFR-04・NFR-06・DS-06・DS-21・DS-25

| 前提 | 入力 | 手順 | 期待結果 | 後処理 |
| --- | --- | --- | --- | --- |
| Linux、ルート /r、選択版 demo 1.0 の foo に launch=[{root}/installs/demo/1.0/bin/tool, a b] の2要素 | which foo と shim 経由の foo x | 通常の両結果を採取し、両 TOML を不正にして shim のみ再実行。自動走査なし | which は /r/installs/demo/1.0/bin/tool と `a b` の2行、0。両起動の argv は [/r/installs/demo/1.0/bin/tool, a b, x] の3語。shim の設定・定義 TOML 読取と通信はゼロ | 共通後処理 |
| 有効版と外部実体あり | 索引欠落、不正 JSON、未知 schema | 各々 shim と which を要求 | 起動ゼロ。E1、索引パスと reshim、126。which は stdout 空で 1 | 共通後処理 |

## UT-111

**対象　プロセス引数と終了値**　FR-13・NFR-04・DS-21・DS-25

| 前提 | 入力 | 手順 | 期待結果 | 後処理 |
| --- | --- | --- | --- | --- |
| Windows、管理版 foo.cmd と foo.bat | 引数1個に NUL・CR・LF を一つずつ含める | OS 起動前の引数変換に直接渡し、shim の起動要求を監視 | 子を作らず E5、126、該当文字の除去を案内 | 共通後処理 |
| Windows、管理版 foo.exe、Job 登録失敗 | 呼出名直後が `  "a b" ""` | 終了値を 0、1、2、255、256、3221225477 に固定 | 空白を含む末尾を保持、子を再開し各値をそのまま返す | 共通後処理 |
| Linux、自動走査ありの待機型 | 子の終了が SIGTERM（15） | 時刻確認と返却値を採取 | 終了時の走査要否を確認し 143 | 共通後処理 |

## UT-112

**対象　同時指定の環境変数**　FR-08・FR-20・DS-22・DS-23・DS-24・DS-35

| 前提 | 入力 | 手順 | 期待結果 | 後処理 |
| --- | --- | --- | --- | --- |
| 同梱 go、java、android-sdk の導入版を有効化。親の GOROOT、GOBIN、GOMODCACHE、JAVA_HOME は old | exec -- go と env --json | 起動先、子環境、JSON の env を比較 | 選択版の go。先頭3変数は子で削除、JSON で null。両方で GOPATH はルート内 data/go/gopath、GOTOOLCHAIN=local、JAVA_HOME は選択 JDK の導入先。親は不変 | 共通後処理 |

## UT-113

**対象　追加コマンドの競合と版固有の探索**　FR-15・FR-18・FR-27・DS-21・DS-23・DS-24・DS-27・DS-36

| 前提 | 入力 | 手順 | 期待結果 | 後処理 |
| --- | --- | --- | --- | --- |
| 有効な a の共有先と b の版別 bin に追加分 foo、外部なし | 全記録を公開後に foo を解決 | shim、exec、env の完成 PATH を比較 | 索引は [a,b]、shim は a、exec は b、env では b の bin が a の共有先に先行 | 共通後処理 |
| Windows、python 1.0 と 2.0、black は 1.0 だけ、外部なし | 各版で pip と black を解決 | 起動先と固定引数を採取 | pip は各版の python.exe と -m pip。black は 1.0 の実体、2.0 では E3 で 127 | 共通後処理 |

## UT-114

**対象　再走査で更新する項目**　FR-09・FR-20・FR-28・DS-09・DS-15・DS-18・DS-26・DS-27

| 前提 | 入力 | 手順 | 期待結果 | 後処理 |
| --- | --- | --- | --- | --- |
| Windows、demo 1.0 の選択肢 mode=A（A・B を許可）、env X=old、console_utf8 空。別ツール go も導入 | config.toml の設定を mode=B、X=new、console_utf8=[demo] にし demo の bin に foo.exe を追加 | reshim demo 1.0 後と、同版を単版削除して再導入した後の記録を比較 | 再走査で X=new、対象に demo、mode=A、base は元のまま。foo と go の shim が有効。再導入後は mode=B | 共通後処理 |

## UT-115

**対象　管理版の保存先**　FR-08・FR-29・DS-22・DS-36

| 前提 | 入力 | 手順 | 期待結果 | 後処理 |
| --- | --- | --- | --- | --- |
| Windows、管理版 node と pnpm、親にツール変数なし | 各 shim の子環境を取得 | ルート相対で保存先を照合 | node は npm_config_prefix=data/node/npm、npm_config_cache=cache/node、YARN_GLOBAL_FOLDER=data/node/yarn、YARN_CACHE_FOLDER なし。pnpm は PNPM_HOME=data/pnpm、状態はその state、キャッシュは cache/pnpm、PNPM_CONFIG_UPDATE_NOTIFIER=false。親は不変 | 共通後処理 |
