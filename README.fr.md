[![Dual-Site by XIDOA](assets/dual-site.png)](https://www.xidoa.it/)

<p align="center">
<img alt="Codex" src="https://img.shields.io/badge/OpenAI-Codex-0F766E?style=flat-square">
<img alt="Claude Code" src="https://img.shields.io/badge/Anthropic-Claude%20Code-B45332?style=flat-square">
<img alt="8 languages" src="https://img.shields.io/badge/README-8%20languages-6741C4?style=flat-square">
<img alt="Python 3.9+" src="https://img.shields.io/badge/HTML%20check-Python%203.9%2B-2563AB?style=flat-square">
</p>

[English](README.md) · [Italiano](README.it.md) · [Español](README.es.md) · **Français** · [Deutsch](README.de.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [Português (BR)](README.pt-BR.md)

# Un site, deux vues par langue

Dual-Site crée des pages visuelles pour les visiteurs et du HTML léger pour les agents IA à partir des mêmes contenus. Modifiez le tarif d’un cours une seule fois et régénérez les deux vues.

| | Visiteurs | Agents IA |
|---|---|---|
| IT | `/it/corsi/tornio/` | `/it/ai/corsi/tornio/` |
| EN | `/en/classes/wheel/` | `/en/ai/classes/wheel/` |
| HTML | Photos, horaires et réservation | Tarif, durée, prérequis et lien de réservation sans JavaScript |

## Installation

Avec Node.js et npm, installez la skill pour les deux outils dans votre compte. Pour un seul outil, gardez uniquement son nom après `-a`.

```sh
npx skills@1.11.0 add tonypalmisano/dual-site --skill dual-site -a codex claude-code -g
```

<details>
<summary>Sans Node.js</summary>

[Download ZIP](https://github.com/tonypalmisano/dual-site/archive/refs/heads/main.zip) · `dual-site-main` → `dual-site`

Décompressez le ZIP et copiez le dossier contenant SKILL.md à l’emplacement indiqué. Choisissez une seule méthode.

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

## Premier essai

**Codex** `$dual-site` · **Claude Code** `/dual-site`

Ouvrez une nouvelle session dans le projet et ajoutez cette demande à la commande.

> Analyse le code et propose un plan des deux vues pour chaque langue. Demande uniquement les informations manquantes. Ne modifie aucun fichier pour le moment.

La skill détecte les langues actives, demande lesquelles ajouter et propose un public cible à préciser. Elle demande les objectifs uniquement en cas de doute. Relancez-la pour synchroniser les modifications.

## Anti-cloaking

Les deux vues sont accessibles par des liens publics. Évitez de cacher des offres aux visiteurs ou de les modifier pour les robots. Vérifiez le serveur et le CDN. L’indexation et les citations ne sont pas garanties.

[Google Search](https://developers.google.com/search/docs/essentials/spam-policies#cloaking) · [QA](references/qa.md#anti-cloaking)

## Vérification

Le vérificateur HTML facultatif utilise uniquement la bibliothèque standard de Python. Consultez les guides techniques en anglais.

[Python 3.9+](scripts/check_views.py) · [QA](references/qa.md) · [Skill](SKILL.md) · [Discovery](references/discovery.md) · [Brief](references/brief.md) · [Build](references/build.md)

---

**[XIDOA](https://www.xidoa.it/)** · [GitHub Issues](https://github.com/tonypalmisano/dual-site/issues) · [Skills CLI](https://github.com/vercel-labs/skills)
