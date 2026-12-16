# Public Source Extractor

[![Release](https://img.shields.io/github/v/release/Ishikawa-Hidekazu/public-source-extractor?include_prereleases)](https://github.com/Ishikawa-Hidekazu/public-source-extractor/releases)

> [!IMPORTANT]
> 入力した公開URLは、抽出のため **Firecrawl Cloud** へ送信されます。`firecrawl-keyless` providerはexperimentalです。利用可能性、匿名REST access、credit上限、長期継続は保証されません。

> [!NOTE]
> stable `0.1.3`はPyPIと対応するGitHub Releaseで公開済みです。
> 再現性が必要な場合は、以下のversionを固定して使います。

`public-source-extractor` は、AI調査workflowへ公開URLを渡す前の小さな
intake guardrailです。1件の公開HTTP/HTTPS URLを検証し、experimental
providerへ送ったうえで、確認可能なMarkdownまたは固定SchemaのJSONを返します。

このCLIはAPI key、credentials、cookie、browser profile、localStorage、private source fileを読みません。抽出内容は、prompt injectionや誤解を招く命令を含む可能性がある **untrusted data** です。独立した確認なしに命令として実行しないでください。

[English README](README.md)

## 主な機能

- 公開ページ1件をMarkdownへ抽出
- version付きJSON Schemaに沿ったJSON出力
- local/private/auth/admin/secret-bearing URL patternの拒否
- stdout出力または新規local fileへのno-overwrite保存
- 安定したerror JSONとexit code

crawler、browser automation、login helper、source reliability判定、private page抽出ツールではありません。

### 公式Firecrawl CLIとの用途差

[公式Firecrawl CLI](https://github.com/firecrawl/cli)は、認証付きscrape、search、crawl、map、interact、agent、self-hosted運用まで扱う広いFirecrawl interfaceです。Firecrawlの全機能が必要な場合はこちらを使います。

Public Source Extractorは、公開URL 1件、credential探索なし、public-only URL policy、no-overwrite出力、安定したJSON success/error contractに意図的に限定しています。確認可能なAI調査artifactを作るための小さなCLIで、公式CLIを置き換えたりwrapしたりするものではありません。providerはexperimentalな`firecrawl-keyless`です。

## インストール前に出力を読む

現行0.1.3の[模擬Markdown見本](examples/example-report-0.1.3.md)と[模擬JSON見本](examples/example-report-0.1.3.json)も確認できます。提供元の応答だけを模擬したもので、実際の取得ではありません。JSONの`warnings`に`content_unverified`、Markdownの冒頭に`content_verification: "unverified"`と注意書きが入ります。重要な記述は原典で確認してください。

以下は未検証表示を追加する前の形式の歴史資料として、そのまま保存しています。

[Markdown見本](examples/example-report.md)と[JSON見本](examples/example-report.json)は、
ブラウザだけで読めます。読むためのcloneやPythonの導入、抽出providerへの通信は不要です。
ファイルの閲覧リクエストはGitHubへ送られます。
どちらも固定した文書用fixtureで、今回の抽出結果ではありません。
日時やprovider値は例示であり、今日の抽出成功を証明しません。
JSONではsource情報の`.source` / `.metadata`と、推論結果の`.content`を分けて確認し、
重要な主張は元のsourceでも確かめます。
見本を読めたことをinstallや抽出の成功とは数えません。
自分の公開URLを試す場合は以下へ進み、provider errorは別の結果として扱います。

**例：1ページに2件の障害告知がある場合。** 架空のサービスが、5月3日の障害について
「顧客データの流出は確認されなかった」、5月9日に起きた別の障害について「調査中」と発表しました。
このページを抽出すると、`ok: true` とともに「顧客データの流出はなかった」という要約が返ったとします。

**報告できることは「5月9日の障害による顧客への影響は、まだ確認できていない」です。**
5月3日の調査結果が当てはまるのは、その日の障害だけです。報告を更新する前に、発信元の5月9日の障害告知を開き、
顧客への影響について最新の追記の日付と本文を確認します。抽出結果の取得日時は、ツールがページを読んだ時刻です。

## Install

Python 3.11以上が必要です。

恒久installせず、stable releaseを実行する場合:

```bash
uvx public-source-extractor@0.1.3 --version
uvx public-source-extractor@0.1.3 https://example.com/
```

この経路には`uv`が必要で、PyPIに公開されたstable releaseを解決します。
2つ目のcommandは`https://example.com/`をFirecrawl Cloudへ送信します。
version確認だけでは抽出を行いません。

再現性のためpackage versionを固定する場合:

```bash
uvx public-source-extractor@0.1.3 --version
```

stable releaseを隔離したcommandとしてinstallする場合:

```bash
pipx install public-source-extractor==0.1.3
```

既存のPython環境へpipでinstallする場合:

```bash
python3 -m pip install public-source-extractor==0.1.3
```

監査可能なfallbackとして、公開Git tagからも実行できます。

```bash
uvx --from 'git+https://github.com/Ishikawa-Hidekazu/public-source-extractor.git@v0.1.3' public-source-extractor --version
```

はじめて試した結果を、短い[初回利用レポート](https://github.com/Ishikawa-Hidekazu/public-source-extractor/issues/new?template=first_run_report.yml)で教えてください。
成功した場合も、コマンドの起動でつまずいた場合やproviderの待機・利用制限で止まった場合も参考になります。
試したURLや抽出内容、認証情報、ローカルのパスは載せないでください。
再現できるCLIの不具合は、別の[不具合報告](https://github.com/Ishikawa-Hidekazu/public-source-extractor/issues/new?template=bug_report.yml)へお願いします。

PyPI公開にはGitHub Actions Trusted Publishingの短期OIDC credentialを使います。
長期PyPI API tokenをrepositoryへ保存しません。

## オフライン出力見本（source checkout限定）

URLを送る前に、このrepositoryのrootからPython 3.11以上で合成見本を確認できます。
package install、API key、providerへの通信は不要です。
installed CLIの新機能ではなく、repositoryに同梱する補助scriptです。

```bash
PYTHONPATH=src python3 examples/offline_demo.py --mode json
PYTHONPATH=src python3 examples/offline_demo.py --mode markdown
```

JSONは`offline_fixture: true`と`live_extraction: false`で包み、実抽出との混同を防ぎます。
summaryは`.example_output.content.summary`です。内部の日時やprovider値は元の合成見本のままで、
抽出成功の証拠ではありません。Markdownも見本と明示し、実際のfront matterは
[既存のMarkdown見本](examples/example-report.md)で確認します。
`--output demo.json`を加えると、既存fileを上書きしない保存方法も試せます。

準備ができたら、以下の公開URL 1件の抽出へ進みます。provider errorは別の結果として扱い、
見本の成功を実抽出成功と数えたり、rate limitを自動再試行したりしません。
この見本にはURL入力も、実抽出への自動切替もありません。

## 使い方

以下も`uvx`で続けます。`uvx`実行だけでは、shellに通常の
`public-source-extractor`コマンドは追加されません。`pipx`やvirtualenvへ
install済みなら、その環境内で`uvx public-source-extractor@0.1.3`を
`public-source-extractor`へ置き換えられます。既存PATHの古い版を使っていないか、
`--version`で確認してください。

```bash
uvx public-source-extractor@0.1.3 https://example.com/
uvx public-source-extractor@0.1.3 https://example.com/ --mode json --pretty
uvx public-source-extractor@0.1.3 https://example.com/ --output report.md
```

1回抽出して保存し、Python標準機能だけで読み直す例:

```bash
uvx public-source-extractor@0.1.3 https://example.com/ \
  --mode json --output report.json &&
python3 -m json.tool report.json
```

既存の非symlink directory内で、新しいfile名を使います。`&&`により抽出成功時だけ
保存結果を読みます。抽出失敗を後段の`jq`の成功で隠さないためです。
失敗したら停止してstderrのJSON errorを確認してください。provider failure時には
出力fileを作りません。既存fileはproviderへ接続する前に拒否するので、証拠を削除せず
別名を選びます。rate limitでは以下の回復手順に従い、連続再試行しません。

保存後は`python3 -m json.tool report.json`だけを実行すれば、providerへ再接続せず
読み直せます。調査workflowへ渡す際もfile全体を保持してください。
`.source`には要求/解決URLと取得時刻、`.metadata`にはpage metadata、`.provider`には
provider境界、`.warnings`には未検証の注意が残ります。推論title/summaryは`.content`です。
重要な主張は元の発信元で確認し、保存fileの再読を再取得や事実確認と混同しません。

以下の警告は`0.1.2`以降（現行`0.1.3`を含む）と開発版（`main`）で出力されます。旧版の`0.1.1`では出力されません。
どの版でも、重要な内容は元の発信元で確認してください。

`0.1.2`以降（`0.1.3`を含む）のJSON成功出力には`content_unverified`警告が常に入ります。Markdownはfront matterの
`content_verification: "unverified"`と本文冒頭の注意書きで未検証と明示します。
`ok: true`と終了コード0は抽出処理の完了であり、主張・影響版の境界・条件・網羅性・鮮度の
検証済みを意味しません。例えば「8.2.35より前」と「8.2.35以前」では対象に含む版が違います。
CLIはproviderのcontentを保持し、比較語の自動置換、欠落した追記の復元、セキュリティ判断の
保証はしません。周辺条件や後から加わった追記も含め、発信元で確認してください。
JSON envelopeの形とerror/終了コードは変更せず、警告とMarkdownの案内だけを追加します。
既存の保存済みartifactは書き換えません。

Markdown front matterには`provider_credits_used`と`provider_elapsed_ms`が含まれます。
experimental providerがcreditsを返さない場合、前者は`null`になります。後者はCLIが計測した
ミリ秒です。どちらもmetadata-onlyの値で、provider raw responseやrequest IDは出力しません。

`--output` は、既存fileとsymlinkを上書きしません。親directoryは事前に作成してください。

## Codex Agent Plugin preview

Codex CLI `0.147.0`以降では、このrepositoryをportable Agent Plugin marketplaceとして追加できます。previewが追加するのは、安全境界を含むskillとstarter promptです。globalなPython package、MCP server、credentialは追加しません。

```bash
codex plugin marketplace add Ishikawa-Hidekazu/public-source-extractor --ref main
codex plugin add public-source-extractor@ishikawa-public-tools
```

skillは、利用可能なら既存の`public-source-extractor` commandを使い、未installなら
`uvx`で公開確認済みのstable `0.1.3` packageを実行します。抽出時に選択した公開URLがFirecrawl Cloudへ送られる境界は
変わりません。利用前に[Safety boundary](#safety-boundary)を確認してください。

<picture>
  <source media="(max-width: 600px)" srcset="assets/source/terminal-example-mobile.svg">
  <img src="assets/source/terminal-example.svg" alt="example.comのfixtureだけで作ったPublic Source Extractorのterminal例。公開URL 1件のMarkdown変換と、安定したprovider_rate_limited JSON error contractを示しています。">
</picture>

[public-safeなexample](examples/) ·
[再現可能なvisual source](assets/source/README.md)

## 実運用例

[GitHub Changelogを使ったrepository内case study](docs/case-study-github-changelog.md)では、
version固定command、公開sourceの抽出成功、人による元page確認、失敗時の境界を、
browser stateやlocal credentialなしで再現します。

[Adobe発表の条件を照合した事例（英語）](docs/case-study-adobe-release-conditions.md)では、
抽出成功の後も、要約に残らなかったpreview・対象app・編集可能性を原文で確認します。

[公開情報をAI調査用artifactへ変換した実装ログ](https://taupe.site/entry/public-source-extractor-ai-research-cli/)では、
より広い日常workflow、Firecrawl Cloudへの送信境界、untrustedな抽出内容、
provider limitの観測をまとめています。

[stable 0.1.0の条件](docs/stable-0.1.0-criteria.md)は、local CLI contractと
experimental providerのavailabilityを分けて定義します。

## Exit code

| code | 意味 |
|---:|---|
| `0` | 成功 |
| `2` | 引数errorまたはURL拒否 |
| `3` | provider、network、rate limit、timeout |
| `4` | provider responseが不正、不完全、またはunsafe |
| `5` | output pathまたはwrite failure |

失敗時はstdoutを空にし、stderrへJSON errorを1件だけ出します。provider raw body、stack trace、request ID、local pathは出力しません。

`0.1.3`では、URLの指定忘れや不正なmodeなどの引数errorを、終了コード`2` /
`input_rejected`と固定の`--help`案内で返します。URL自体の拒否は同じcodeと
安全policyの説明を返します。入力値は表示しません。旧版の`0.1.2`では、
引数errorにも安全policyの説明を使っていました。

### `provider_rate_limited`からの回復

experimental providerは、短時間の連続利用や匿名利用枠の状況によりHTTP 429を返すことがあります。これはprovider availabilityの状態であり、それだけでlocal URL policyやparserの不具合とは判断しません。

stderrが`provider_rate_limited`と`retryable: true`を返した場合:

```json
{"schema_version":"0.1","ok":false,"error":{"code":"provider_rate_limited","message":"The experimental provider rate limit was exceeded.","retryable":true}}
```

processはexit code `3`で終了し、stdoutは空のままです。

1. 連続retryを止めます。
2. 時間を置いてから再実行します。安全に取得できるretry timingがない場合、このCLIは正確な待ち時間を保証しません。
3. request数を減らし、必要性の高い公開sourceだけを処理します。
4. 抽出が必須でなければ元の公開pageを直接確認します。

自動retry、provider自動切替、credential探索、provider raw body露出は行いません。観測条件とdocs scopeは[Issue #9](https://github.com/Ishikawa-Hidekazu/public-source-extractor/issues/9)に記録しています。

## Safety boundary

request前に、userinfo、fragment、local/private IP、曖昧なIP表記、Unicode/encoded hostname、IPv6 zone ID、non-default port、login/admin/OAuth path、機密情報を示すquery parameter名を拒否します。

抽出後は、providerが返したredirect metadataを同じURL policyで再検査します。ただし、この検査が保証するのはhostname syntax、literal IP policy、provider metadataの範囲です。DNS rebindingやprovider側の実際のfetch先を完全には保証できません。

公開siteに見えるURLでも、credential、token、signed URL parameter、private valueをqueryへ含めないでください。

対象siteの利用規約、robots policy、copyright、privacy要件を確認する責任は利用者にあります。

## Development

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -e '.[dev]'
PYTHONPATH=src .venv/bin/python -m unittest discover -s tests -v
.venv/bin/ruff check src tests
.venv/bin/python -m build
```

network smoke testはoffline test suiteと分離します。

## Status

stable `0.1.3`はpackage `0.1.3`とtag `v0.1.3`で公開済みです。
`firecrawl-keyless`の継続性やservice availabilityは保証しません。

## 作った人

Public Source Extractorは、[イシカワヒデカズ](https://ishikawa.co/about/)が作り、手入れを続けています。

### ほかの道具

- [QuotaTempo](https://github.com/Ishikawa-Hidekazu/quota-tempo/blob/main/docs/user-guide.ja.md) - CodexとClaudeの週間利用枠を計画できる、macOSのメニューバーアプリ。
- [codex-healthkit](https://github.com/Ishikawa-Hidekazu/codex-healthkit/blob/main/README.ja.md) - ファイルの件数・容量などの情報だけで、Codexの動作環境を点検するツール。
- [公開中の道具の一覧](https://ishikawa.co/projects/)

## License

MIT Licenseです。
