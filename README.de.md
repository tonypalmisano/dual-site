[![Dual-Site by XIDOA](assets/dual-site.png)](https://www.xidoa.it/)

<p align="center">
<img alt="Codex" src="https://img.shields.io/badge/OpenAI-Codex-0F766E?style=flat-square">
<img alt="Claude Code" src="https://img.shields.io/badge/Anthropic-Claude%20Code-B45332?style=flat-square">
<img alt="8 languages" src="https://img.shields.io/badge/README-8%20languages-6741C4?style=flat-square">
<img alt="Python 3.9+" src="https://img.shields.io/badge/HTML%20check-Python%203.9%2B-2563AB?style=flat-square">
</p>

[English](README.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Français](README.fr.md) · **Deutsch** · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [Português (BR)](README.pt-BR.md)

# Eine Website, zwei Ansichten pro Sprache

Dual-Site erstellt aus denselben Inhalten visuelle Seiten für Menschen und schlanke HTML-Seiten für KI-Agenten. Ändere einen Kurspreis an einer Stelle und erzeuge beide Ansichten neu.

| | Für Menschen | Für KI-Agenten |
|---|---|---|
| IT | `/it/corsi/tornio/` | `/it/ai/corsi/tornio/` |
| EN | `/en/classes/wheel/` | `/en/ai/classes/wheel/` |
| HTML | Fotos, Termine und Buchung | Preis, Dauer, Voraussetzungen und Buchungslink ohne JavaScript |

## Installation

Mit Node.js und npm installierst du den Skill für beide Tools in deinem Benutzerkonto. Für ein einzelnes Tool behalte nur seinen Namen hinter `-a`.

```sh
npx skills@1.11.0 add tonypalmisano/dual-site --skill dual-site -a codex claude-code -g
```

<details>
<summary>Ohne Node.js</summary>

[Download ZIP](https://github.com/tonypalmisano/dual-site/archive/refs/heads/main.zip) · `dual-site-main` → `dual-site`

Entpacke die ZIP-Datei und kopiere den Ordner mit SKILL.md an den angegebenen Ort. Wähle nur eine Installationsmethode.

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

## Erster Test

**Codex** `$dual-site` · **Claude Code** `/dual-site`

Öffne eine neue Sitzung im Projekt und ergänze den Befehl um diese Bitte.

> Analysiere den Code und skizziere beide Ansichten für jede Sprache. Frage nur nach fehlenden Angaben. Ändere vorerst keine Dateien.

Der Skill erkennt aktive Sprachen, fragt nach weiteren und schlägt eine Zielgruppe vor, die du anpassen kannst. Er fragt nur bei unklaren Zielen nach. Starte ihn erneut, um Änderungen abzugleichen.

## Anti-cloaking

Beide Ansichten sind öffentlich verlinkt. Verberge keine Angebote vor Menschen und ändere sie nicht für Crawler. Prüfe Server und CDN separat. Es gibt keine Garantie für Indexierung oder Zitate.

[Google Search](https://developers.google.com/search/docs/essentials/spam-policies#cloaking) · [QA](references/qa.md#anti-cloaking)

## Prüfung

Das optionale HTML-Prüfskript nutzt nur die Python-Standardbibliothek. Die technischen Anleitungen sind auf Italienisch.

[Python 3.9+](scripts/check_views.py) · [QA](references/qa.md) · [Skill](SKILL.md) · [Discovery](references/discovery.md) · [Brief](references/brief.md) · [Build](references/build.md)

---

**[XIDOA](https://www.xidoa.it/)** · [GitHub Issues](https://github.com/tonypalmisano/dual-site/issues) · [Skills CLI](https://github.com/vercel-labs/skills)
