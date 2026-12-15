[![Dual-Site by XIDOA](assets/dual-site.png)](https://www.xidoa.it/)

<p align="center">
<img alt="Codex" src="https://img.shields.io/badge/OpenAI-Codex-0F766E?style=flat-square">
<img alt="Claude Code" src="https://img.shields.io/badge/Anthropic-Claude%20Code-B45332?style=flat-square">
<img alt="8 languages" src="https://img.shields.io/badge/README-8%20languages-6741C4?style=flat-square">
<img alt="Python 3.9+" src="https://img.shields.io/badge/HTML%20check-Python%203.9%2B-2563AB?style=flat-square">
</p>

[English](README.md) · [Italiano](README.it.md) · **Español** · [Français](README.fr.md) · [Deutsch](README.de.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [Português (BR)](README.pt-BR.md)

# Un sitio, dos vistas por idioma

Dual-Site genera páginas visuales para personas y HTML ligero para agentes de IA a partir del mismo contenido. Cambia el precio de un curso una vez y vuelve a generar ambas vistas.

| | Para personas | Para agentes de IA |
|---|---|---|
| IT | `/it/corsi/tornio/` | `/it/ai/corsi/tornio/` |
| EN | `/en/classes/wheel/` | `/en/ai/classes/wheel/` |
| HTML | Fotos, horarios y reservas | Precio, duración, requisitos y enlace de reserva sin JavaScript |

## Instalación

Con Node.js y npm puedes instalar la skill para ambas herramientas a nivel de usuario. Para instalarla en una sola, deja únicamente su nombre después de `-a`.

```sh
npx skills@1.11.0 add tonypalmisano/dual-site --skill dual-site -a codex claude-code -g
```

<details>
<summary>Sin Node.js</summary>

[Download ZIP](https://github.com/tonypalmisano/dual-site/archive/refs/heads/main.zip) · `dual-site-main` → `dual-site`

Descomprime el ZIP y copia la carpeta que contiene SKILL.md en la ruta indicada. Usa un solo método de instalación.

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

## Primera prueba

**Codex** `$dual-site` · **Claude Code** `/dual-site`

Abre una sesión nueva en el proyecto y añade esta petición al comando.

> Analiza el código y propón un mapa de ambas vistas por idioma. Pregúntame solo por los datos que falten. Por ahora no modifiques archivos.

La skill detecta los idiomas activos, pregunta cuáles añadir y propone un público que puedes ajustar. Solo pregunta por objetivos si hay dudas. Vuelve a ejecutarla para sincronizar cambios.

## Anti-cloaking

Ambas vistas tienen enlaces públicos. Evita ocultar ofertas a las personas o cambiarlas para los rastreadores. Verifica el servidor y la CDN. No se garantizan la indexación ni las citas.

[Google Search](https://developers.google.com/search/docs/essentials/spam-policies#cloaking) · [QA](references/qa.md#anti-cloaking)

## Verificación

El verificador HTML opcional solo usa la biblioteca estándar de Python. Consulta las guías técnicas en italiano.

[Python 3.9+](scripts/check_views.py) · [QA](references/qa.md) · [Skill](SKILL.md) · [Discovery](references/discovery.md) · [Brief](references/brief.md) · [Build](references/build.md)

---

**[XIDOA](https://www.xidoa.it/)** · [GitHub Issues](https://github.com/tonypalmisano/dual-site/issues) · [Skills CLI](https://github.com/vercel-labs/skills)
