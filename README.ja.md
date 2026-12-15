[![Dual-Site by XIDOA](assets/dual-site.png)](https://www.xidoa.it/)

<p align="center">
<img alt="Codex" src="https://img.shields.io/badge/OpenAI-Codex-0F766E?style=flat-square">
<img alt="Claude Code" src="https://img.shields.io/badge/Anthropic-Claude%20Code-B45332?style=flat-square">
<img alt="8 languages" src="https://img.shields.io/badge/README-8%20languages-6741C4?style=flat-square">
<img alt="Python 3.9+" src="https://img.shields.io/badge/HTML%20check-Python%203.9%2B-2563AB?style=flat-square">
</p>

[English](README.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · **日本語** · [简体中文](README.zh-CN.md) · [Português (BR)](README.pt-BR.md)

# ひとつのサイトに、言語ごとに二つの表示

Dual-Site は同じコンテンツから、人向けの視覚的なページと AI エージェント向けの軽量な HTML を生成します。講座の料金を一か所で更新し、両方を再生成できます。

| | 人向け | AI エージェント向け |
|---|---|---|
| IT | `/it/corsi/tornio/` | `/it/ai/corsi/tornio/` |
| EN | `/en/classes/wheel/` | `/en/ai/classes/wheel/` |
| HTML | 写真、日程、予約画面 | 料金、所要時間、参加条件、予約リンクを JavaScript なしで確認可能 |

## インストール

Node.js と npm で両ツールにユーザー単位で導入します。片方だけなら、対象のツール名だけを次のオプションの後に残してください。 `-a`。

```sh
npx skills@1.11.0 add tonypalmisano/dual-site --skill dual-site -a codex claude-code -g
```

<details>
<summary>Node.js を使わない場合</summary>

[Download ZIP](https://github.com/tonypalmisano/dual-site/archive/refs/heads/main.zip) · `dual-site-main` → `dual-site`

ZIP を展開し、SKILL.md が入ったフォルダーを指定先にコピーします。インストール方法は一つだけ選んでください。

| | macOS / Linux | Windows |
|---|---|---|
| Codex | `~/.codex/skills/dual-site/` | `%USERPROFILE%\.codex\skills\dual-site\` |
| Claude Code | `~/.claude/skills/dual-site/` | `%USERPROFILE%\.claude\skills\dual-site\` |

**Git · macOS / Linux**

```sh
# Codex
git clone https://github.com/tonypalmisano/dual-site.git "${CODEX_HOME:-$HOME/.codex}/skills/dual-site"
# Claude Code
git clone https://github.com/tonypalmisano/dual-site.git "$HOME/.claude/skills/dual-site"
```

</details>

## 初めての使い方

**Codex** `$dual-site` · **Claude Code** `/dual-site`

プロジェクトで新しいセッションを開き、コマンドに次の依頼を続けます。

> コードを調べ、各言語の両方のページ構成を提案してください。不足情報だけを質問し、まだファイルは変更しないでください。

使用中の言語を検出し、追加する言語を尋ねます。想定する利用者層は修正できます。目的が不明な場合だけ確認します。変更を同期するには再実行してください。

## Anti-cloaking

両方のページに公開リンクを設けます。人に隠したりクローラーだけに異なる条件を示したりしないでください。サーバーと CDN も検証します。インデックス登録や引用は保証されません。

[Google Search](https://developers.google.com/search/docs/essentials/spam-policies#cloaking) · [QA](references/qa.md#anti-cloaking)

## 検証

任意の HTML 検証ツールは Python 標準ライブラリのみを使います。技術資料はイタリア語です。

[Python 3.9+](scripts/check_views.py) · [QA](references/qa.md) · [Skill](SKILL.md) · [Discovery](references/discovery.md) · [Brief](references/brief.md) · [Build](references/build.md)

---

**[XIDOA](https://www.xidoa.it/)** · [GitHub Issues](https://github.com/tonypalmisano/dual-site/issues) · [Skills CLI](https://github.com/vercel-labs/skills)
