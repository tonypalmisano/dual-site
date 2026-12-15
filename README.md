# dual-site

Skill per **Codex e Claude Code** che crea e mantiene due versioni di un sito per ogni lingua, a partire dagli stessi contenuti.

- **Per le persone** prepara pagine visuali con navigazione accessibile e percorsi per contattare, prenotare o acquistare.
- **Per gli agenti AI** genera pagine HTML leggere, consultabili senza JavaScript, con risposte puntuali, condizioni e link alle azioni.

Le due viste sono pubbliche e collegate tra loro. Il formato testuale facilita la consultazione, senza garantire citazioni o posizionamento nei motori AI.

## Installazione

[Scarica lo ZIP](https://github.com/tonypalmisano/dual-site/archive/refs/heads/main.zip), estrailo e rinomina la cartella che contiene `SKILL.md` da `dual-site-main` a `dual-site`. Copiala nella directory del tuo strumento. Crea le cartelle mancanti e apri una nuova sessione.

| Strumento | macOS e Linux | Windows |
|---|---|---|
| Codex | `~/.codex/skills/dual-site/` | `%USERPROFILE%\.codex\skills\dual-site\` |
| Claude Code | `~/.claude/skills/dual-site/` | `%USERPROFILE%\.claude\skills\dual-site\` |

Verifica che `SKILL.md` sia direttamente dentro `dual-site`. Se usi entrambi gli strumenti, installa la cartella in entrambi i percorsi.

In alternativa, con Git su macOS o Linux, esegui il comando relativo al tuo strumento in una destinazione nuova.

**Codex**

```sh
git clone https://github.com/tonypalmisano/dual-site.git "${CODEX_HOME:-$HOME/.codex}/skills/dual-site"
```

**Claude Code**

```sh
git clone https://github.com/tonypalmisano/dual-site.git "$HOME/.claude/skills/dual-site"
```

## Prima prova

Apri la cartella del sito. In Codex scrivi `$dual-site`, in Claude Code `/dual-site`. Per una prima analisi puoi aggiungere al comando questa richiesta.

> Analizza il progetto e ricava il brief dal codice. Proponi la mappa delle due viste per ogni lingua. Fammi solo le domande necessarie. Per ora non modificare alcun file.

Su un sito nuovo la skill raccoglie le informazioni mancanti. Su un progetto esistente riconosce le lingue attive e chiede quali aggiungere. Propone il pubblico di riferimento per conferma o modifica. Chiede gli obiettivi strategici quando le fonti lasciano dubbi.

Per procedere con lo sviluppo puoi chiedere di realizzare e provare entrambe le viste. La sincronizzazione avviene quando richiami la skill. Non viene installato alcun servizio in background.

## Controlli

Il [verificatore HTML](scripts/check_views.py) richiede Python 3.9 o superiore e usa la sola libreria standard. ECC non è necessario. Segui la [guida alle prove](references/qa.md) per preparare il manifest e controllare le pagine generate.

Consulta anche [il flusso della skill](SKILL.md), [l’analisi del progetto](references/discovery.md), [il questionario](references/brief.md) e [l’architettura multilingue](references/build.md).
