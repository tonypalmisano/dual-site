[![Dual-Site by XIDOA](assets/dual-site.png)](https://www.xidoa.it/)

<p align="center">
<img alt="Codex" src="https://img.shields.io/badge/OpenAI-Codex-0F766E?style=flat-square">
<img alt="Claude Code" src="https://img.shields.io/badge/Anthropic-Claude%20Code-B45332?style=flat-square">
<img alt="8 languages" src="https://img.shields.io/badge/README-8%20languages-6741C4?style=flat-square">
<img alt="Python 3.9+" src="https://img.shields.io/badge/HTML%20check-Python%203.9%2B-2563AB?style=flat-square">
</p>

[English](README.md) · **Italiano** · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [Português (BR)](README.pt-BR.md)

# Un sito, due viste per ogni lingua

Dual-Site genera pagine visuali per le persone e HTML leggero per gli agenti AI dagli stessi contenuti. Aggiorna il prezzo di un corso in un solo punto e rigenera entrambe le viste.

| | Per le persone | Per gli agenti AI |
|---|---|---|
| IT | `/it/corsi/tornio/` | `/it/ai/corsi/tornio/` |
| EN | `/en/classes/wheel/` | `/en/ai/classes/wheel/` |
| HTML | Foto, programma e prenotazione | Prezzo, durata, requisiti e link per prenotare, leggibili senza JavaScript |

## Installazione

Con Node.js e npm installa la skill a livello utente per entrambi gli strumenti. Per uno solo lascia il suo nome dopo `-a`.

```sh
npx skills@1.11.0 add tonypalmisano/dual-site --skill dual-site -a codex claude-code -g
```

<details>
<summary>Senza Node.js</summary>

[Download ZIP](https://github.com/tonypalmisano/dual-site/archive/refs/heads/main.zip) · `dual-site-main` → `dual-site`

Estrai lo ZIP e copia la cartella contenente SKILL.md nel percorso indicato. Usa un solo metodo di installazione.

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

## Prima prova

**Codex** `$dual-site` · **Claude Code** `/dual-site`

Apri una nuova sessione nel progetto e aggiungi questa richiesta al comando.

> Analizza il codice e proponi la mappa delle due viste per ogni lingua. Chiedimi solo i dati mancanti. Per ora non modificare i file.

La skill riconosce le lingue attive, chiede quali aggiungere e propone un pubblico da confermare o modificare. Chiede gli obiettivi solo se incerti. Richiamala per sincronizzare le modifiche.

## Anti-cloaking

Le due viste hanno link pubblici. Evita offerte nascoste alle persone o diverse per i crawler. Verifica anche server e CDN. Indicizzazione e citazioni non sono garantite.

[Google Search](https://developers.google.com/search/docs/essentials/spam-policies#cloaking) · [QA](references/qa.md#anti-cloaking)

## Verifiche

Il verificatore HTML facoltativo usa solo la libreria standard di Python. Consulta le guide tecniche in italiano.

[Python 3.9+](scripts/check_views.py) · [QA](references/qa.md) · [Skill](SKILL.md) · [Discovery](references/discovery.md) · [Brief](references/brief.md) · [Build](references/build.md)

---

**[XIDOA](https://www.xidoa.it/)** · [GitHub Issues](https://github.com/tonypalmisano/dual-site/issues) · [Skills CLI](https://github.com/vercel-labs/skills)
