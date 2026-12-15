[![Dual-Site by XIDOA](assets/dual-site.png)](https://www.xidoa.it/)

<p align="center">
<img alt="Codex" src="https://img.shields.io/badge/OpenAI-Codex-0F766E?style=flat-square">
<img alt="Claude Code" src="https://img.shields.io/badge/Anthropic-Claude%20Code-B45332?style=flat-square">
<img alt="8 languages" src="https://img.shields.io/badge/README-8%20languages-6741C4?style=flat-square">
<img alt="Python 3.9+" src="https://img.shields.io/badge/HTML%20check-Python%203.9%2B-2563AB?style=flat-square">
</p>

[English](README.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · **Português (BR)**

# Um site, duas visualizações por idioma

O Dual-Site gera páginas visuais para pessoas e HTML leve para agentes de IA a partir do mesmo conteúdo. Atualize o preço de um curso em um só lugar e gere as duas versões novamente.

| | Para pessoas | Para agentes de IA |
|---|---|---|
| IT | `/it/corsi/tornio/` | `/it/ai/corsi/tornio/` |
| EN | `/en/classes/wheel/` | `/en/ai/classes/wheel/` |
| HTML | Fotos, horários e reservas | Preço, duração, requisitos e link de reserva sem JavaScript |

## Instalação

Com Node.js e npm, instale a skill para as duas ferramentas na sua conta. Para usar apenas uma, mantenha só o nome dela após `-a`.

```sh
npx skills@1.11.0 add tonypalmisano/dual-site --skill dual-site -a codex claude-code -g
```

<details>
<summary>Sem Node.js</summary>

[Download ZIP](https://github.com/tonypalmisano/dual-site/archive/refs/heads/main.zip) · `dual-site-main` → `dual-site`

Extraia o ZIP e copie a pasta que contém SKILL.md para o caminho indicado. Escolha um único método de instalação.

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

## Primeiro teste

**Codex** `$dual-site` · **Claude Code** `/dual-site`

Abra uma nova sessão no projeto e acrescente este pedido ao comando.

> Analise o código e proponha um mapa das duas versões em cada idioma. Pergunte apenas o que faltar. Por enquanto, não altere os arquivos.

A skill identifica os idiomas ativos, pergunta quais adicionar e sugere um público que você pode ajustar. Só pergunta sobre objetivos em caso de dúvida. Execute novamente para sincronizar as alterações.

## Anti-cloaking

As duas versões têm links públicos. Evite ocultar ofertas das pessoas ou alterá-las para rastreadores. Verifique também o servidor e a CDN. Não há garantia de indexação ou citação.

[Google Search](https://developers.google.com/search/docs/essentials/spam-policies#cloaking) · [QA](references/qa.md#anti-cloaking)

## Verificação

O verificador HTML opcional usa apenas a biblioteca padrão do Python. Consulte os guias técnicos em italiano.

[Python 3.9+](scripts/check_views.py) · [QA](references/qa.md) · [Skill](SKILL.md) · [Discovery](references/discovery.md) · [Brief](references/brief.md) · [Build](references/build.md)

---

**[XIDOA](https://www.xidoa.it/)** · [GitHub Issues](https://github.com/tonypalmisano/dual-site/issues) · [Skills CLI](https://github.com/vercel-labs/skills)
