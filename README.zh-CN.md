[![Dual-Site by XIDOA](assets/dual-site.png)](https://www.xidoa.it/)

<p align="center">
<img alt="Codex" src="https://img.shields.io/badge/OpenAI-Codex-0F766E?style=flat-square">
<img alt="Claude Code" src="https://img.shields.io/badge/Anthropic-Claude%20Code-B45332?style=flat-square">
<img alt="8 languages" src="https://img.shields.io/badge/README-8%20languages-6741C4?style=flat-square">
<img alt="Python 3.9+" src="https://img.shields.io/badge/HTML%20check-Python%203.9%2B-2563AB?style=flat-square">
</p>

[English](README.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [日本語](README.ja.md) · **简体中文** · [Português (BR)](README.pt-BR.md)

# 一个网站，每种语言两种视图

Dual-Site 使用同一份内容生成面向访客的可视化页面和面向 AI 智能体的轻量 HTML 页面。只需在一处修改课程价格，即可重新生成两种视图。

| | 访客 | AI 智能体 |
|---|---|---|
| IT | `/it/corsi/tornio/` | `/it/ai/corsi/tornio/` |
| EN | `/en/classes/wheel/` | `/en/ai/classes/wheel/` |
| HTML | 照片、时间表和预订页面 | 无需 JavaScript 即可读取价格、时长、参加条件和预订链接 |

## 安装

使用 Node.js 和 npm 为当前用户的两款工具安装技能。如只使用其中一款，请在以下参数后仅保留对应的工具名称。 `-a`。

```sh
npx skills@1.11.0 add tonypalmisano/dual-site --skill dual-site -a codex claude-code -g
```

<details>
<summary>不使用 Node.js</summary>

[Download ZIP](https://github.com/tonypalmisano/dual-site/archive/refs/heads/main.zip) · `dual-site-main` → `dual-site`

解压 ZIP，将包含 SKILL.md 的文件夹复制到指定位置。只需选择一种安装方式。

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

## 首次使用

**Codex** `$dual-site` · **Claude Code** `/dual-site`

在项目中开启新会话，输入命令并附上以下请求。

> 分析代码，为每种语言规划两种视图的页面结构。只询问缺失的信息，暂时不要修改任何文件。

技能会识别已有语言，询问要添加的语言，并提出可供调整的目标受众。仅在目标不明确时才会询问。重新运行即可同步变更。

## Anti-cloaking

两种视图均通过公开链接访问。请勿向访客隐藏优惠或为爬虫提供不同的交易条件。请另行检查服务器和 CDN。无法保证被收录或引用。

[Google Search](https://developers.google.com/search/docs/essentials/spam-policies#cloaking) · [QA](references/qa.md#anti-cloaking)

## 验证

可选的 HTML 检查工具只使用 Python 标准库。技术指南为意大利语。

[Python 3.9+](scripts/check_views.py) · [QA](references/qa.md) · [Skill](SKILL.md) · [Discovery](references/discovery.md) · [Brief](references/brief.md) · [Build](references/build.md)

---

**[XIDOA](https://www.xidoa.it/)** · [GitHub Issues](https://github.com/tonypalmisano/dual-site/issues) · [Skills CLI](https://github.com/vercel-labs/skills)
