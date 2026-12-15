[![Dual-Site by XIDOA — una persona e un robot consultano lo stesso sito](assets/dual-site.png)](https://www.xidoa.it/)

<h1 align="center">Un sito, due viste per ogni lingua</h1>
<p align="center">Una skill di <a href="https://www.xidoa.it/"><strong>XIDOA</strong></a> per Codex e Claude Code</p>
<p align="center"><a href="#installazione">Installazione</a> · <a href="#prima-prova">Prima prova</a> · <a href="#anti-cloaking">Anti-cloaking</a> · <a href="#controlli">Controlli</a></p>

**Dual-Site** parte dal tuo codice e genera pagine visuali per i clienti e schede HTML leggere per gli agenti AI. Entrambe leggono gli stessi dati. Se cambia il prezzo di un corso, lo aggiorni in un solo punto e rigeneri le due viste.

| Esempio | Per le persone | Per gli agenti AI |
| --- | --- | --- |
| Italiano | `/it/corsi/tornio/` | `/it/ai/corsi/tornio/` |
| English | `/en/classes/wheel/` | `/en/ai/classes/wheel/` |
| Contenuto | Foto, programma e percorso di prenotazione | Durata, prezzo, requisiti e link alla prenotazione, leggibili senza JavaScript |

## Installazione

Con Node.js e npm puoi installare la skill per entrambi gli strumenti con la [CLI Skills di Vercel](https://github.com/vercel-labs/skills). Il comando legge il repository GitHub e installa la skill a livello utente.

```sh
npx skills@1.11.0 add tonypalmisano/dual-site --skill dual-site -a codex claude-code -g
```

Per un solo strumento lascia solo `codex` o `claude-code` dopo `-a`. Apri una nuova sessione nella cartella del tuo sito. Se hai già installato la skill manualmente, scegli un solo metodo per evitare doppioni.

<details>
<summary>Installazione alternativa con ZIP o Git, senza Node.js</summary>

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

</details>

## Prima prova

Apri la cartella del sito. In Codex scrivi `$dual-site`, in Claude Code `/dual-site`. Per una prima analisi puoi aggiungere al comando questa richiesta.

> Analizza il progetto e ricava il brief dal codice. Proponi la mappa delle due viste per ogni lingua. Fammi solo le domande necessarie. Per ora non modificare alcun file.

Su un sito nuovo la skill raccoglie le informazioni mancanti. Su un progetto esistente riconosce le lingue attive e chiede quali aggiungere. Propone il pubblico di riferimento per conferma o modifica. Chiede gli obiettivi strategici quando le fonti lasciano dubbi.

Per procedere con lo sviluppo puoi chiedere di realizzare e provare entrambe le viste. La sincronizzazione avviene quando richiami la skill. Non viene installato alcun servizio in background.

## Anti-cloaking

Chiunque può aprire entrambe le viste tramite link visibili. Il visitatore sceglie il formato tramite URL. La skill vieta di nascondere informazioni commerciali alle persone o indirizzare i crawler verso offerte diverse in base alla loro identità.

La [procedura di verifica](references/qa.md#anti-cloaking) include un confronto sul server. Il controllo dei soli file HTML non può rilevare regole applicate da CDN, proxy o middleware. La conformità va verificata sul sito effettivo. Nessuna garanzia di indicizzazione o citazione.

Approfondisci le [norme antispam di Google sul cloaking](https://developers.google.com/search/docs/essentials/spam-policies#cloaking).

## Controlli

Il [verificatore HTML](scripts/check_views.py) richiede Python 3.9 o superiore e usa la sola libreria standard. ECC non è necessario. Segui la [guida alle prove](references/qa.md) per preparare il manifest e controllare le pagine generate.

Consulta anche [il flusso della skill](SKILL.md), [l’analisi del progetto](references/discovery.md), [il questionario](references/brief.md) e [l’architettura multilingue](references/build.md).
