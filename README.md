[![Dual-Site by XIDOA](assets/dual-site.png)](https://www.xidoa.it/)

<p align="center">
<img alt="Codex" src="https://img.shields.io/badge/OpenAI-Codex-0F766E?style=flat-square">
<img alt="Claude Code" src="https://img.shields.io/badge/Anthropic-Claude%20Code-B45332?style=flat-square">
<img alt="8 languages" src="https://img.shields.io/badge/README-8%20languages-6741C4?style=flat-square">
<img alt="Python 3.9+" src="https://img.shields.io/badge/HTML%20check-Python%203.9%2B-2563AB?style=flat-square">
</p>

**English** · [Italiano](README.it.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [Português (BR)](README.pt-BR.md)

# One site, two views in every language

Dual-Site builds a visual website for people and lightweight HTML pages for AI agents from the same content. Change a course price once and regenerate both views.

| | For people | For AI agents |
|---|---|---|
| IT | `/it/corsi/tornio/` | `/it/ai/corsi/tornio/` |
| EN | `/en/classes/wheel/` | `/en/ai/classes/wheel/` |
| HTML | Photos, schedule and booking | Price, duration, requirements and booking link, readable without JavaScript |

## Install

With Node.js and npm, install globally for both tools. For just one, keep only its name after `-a`.

```sh
npx skills@1.11.0 add tonypalmisano/dual-site --skill dual-site -a codex claude-code -g
```

<details>
<summary>Without Node.js</summary>

[Download ZIP](https://github.com/tonypalmisano/dual-site/archive/refs/heads/main.zip) · `dual-site-main` → `dual-site`

Extract the ZIP and copy the folder containing SKILL.md to the path below. Use only one installation method.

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

## Try it

**Codex** `$dual-site` · **Claude Code** `/dual-site`

Open a new session in your project and append this request to the command.

> Read the code and map both views in each language. Ask only for missing information. Leave all files unchanged for now.

The skill detects active languages, asks which to add and suggests an audience for you to refine. It asks about goals only when unclear. Run it again to sync changes.

## Anti-cloaking

Both views are publicly linked. Never hide offers from people or change them for crawlers. Check server and CDN behavior separately. Indexing and citations are not guaranteed.

[Google Search](https://developers.google.com/search/docs/essentials/spam-policies#cloaking) · [QA](references/qa.md#anti-cloaking)

## Checks

The optional HTML checker uses only the Python standard library. See the Italian technical guides.

[Python 3.9+](scripts/check_views.py) · [QA](references/qa.md) · [Skill](SKILL.md) · [Discovery](references/discovery.md) · [Brief](references/brief.md) · [Build](references/build.md)

---

**[XIDOA](https://www.xidoa.it/)** · [GitHub Issues](https://github.com/tonypalmisano/dual-site/issues) · [Skills CLI](https://github.com/vercel-labs/skills)
