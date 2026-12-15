# Verifica prima della consegna

## Prova il risultato del build

Esegui le verifiche di progetto e controlla la matrice di tutte le pagine e lingue attese. Confronta gli ID e le traduzioni con la sorgente. Controlla chiavi mancanti, stringhe residue, variabili, plurali, contenuti scaduti e link interrotti. Verifica sia la risposta HTTP iniziale sia la pagina renderizzata.

Per HTML statico o risposte HTML salvate in locale usa il verificatore incluso, che richiede Python 3.9+ senza pacchetti aggiuntivi. Se non è disponibile o il progetto usa altri formati, esegui le stesse verifiche con gli strumenti del progetto. Risolvi il percorso dello script dalla cartella della skill. Verifica che il comando produca il riepilogo. Su macOS puoi usare /usr/bin/python3 se funzionante.

```sh
python3 "/percorso/dual-site/scripts/check_views.py" controlli.json dist
```

Crea il manifest di test fuori dalla cartella pubblica. Deriva la copertura dal brief e i valori attesi da fatti verificati, indipendentemente dal risultato del rendering. Esempio ridotto per due pagine visuali con equivalenti testuali:

```json
{
  "locales": ["it", "en"],
  "pages": [
    {
      "id": "wheel",
      "views": {
        "it": {
          "human": "it/tornio/index.html",
          "agent": "it/ai/tornio/index.html",
          "url": "https://example.org/it/tornio/",
          "agentUrl": "https://example.org/it/ai/tornio/",
          "facts": ["90 minuti", "35 €"]
        },
        "en": {
          "human": "en/wheel/index.html",
          "agent": "en/ai/wheel/index.html",
          "url": "https://example.org/en/wheel/",
          "agentUrl": "https://example.org/en/ai/wheel/",
          "facts": ["90 minutes", "€35"]
        }
      }
    }
  ]
}
```

- Ogni ID copre tutte le lingue, salvo un elenco esplicito `locales` sulla singola pagina per eccezioni di mercato documentate. Usa file relativi alla radice di build, URL assoluti e almeno un fatto testuale condiviso per coppia. Per prove locali usa l’origine di test coerente con il build.
- Il profilo predefinito verifica lang, titolo, h1, link reciproci, testo atteso nelle due viste, assenza di script attivi e contenuti multimediali pesanti nella scheda, canonical e hreflang HTML delle pagine visuali multilingue. Imposta `"agentCanonical": "self"` sulla pagina se le schede sono risorse autonome con propri hreflang. Per header, sitemap o anteprime senza SEO usa `--skip-seo` e verifica i segnali a parte.
- L’esito riguarda il manifest fornito. Lo script cerca stringhe normalizzate nel testo HTML e non interpreta CSS, significato, redirect, accessibilità o correttezza linguistica. Un prezzo vecchio potrebbe coesistere con quello nuovo. Controlla anche contraddizioni e pagine omesse.

## Due percorsi indipendenti per lingua

1. **Cliente** — apri la home su mobile e desktop, naviga da tastiera, cambia lingua e vista su una pagina interna, raggiungi un servizio, capisci costo e vincoli e prova l’azione principale in ambiente di test. Controlla tagli di testo, direzione, ordine del focus, etichette e stati d’errore. Verifica manualmente i testi sensibili o segnala cosa richiede revisione madrelingua.
2. **Agente** — partendo dalla home, segui solo link HTML senza JavaScript. Trova la scheda e rispondi nella lingua richiesta a una domanda di idoneità, una su costo o condizioni e una con dato sconosciuto. Registra risposta, evidenza, URL, azione e possibili discrepanze. Una risposta onesta di indisponibilità è corretta se manca la prova. Prova anche che il percorso visuale renda accessibili gli stessi fatti.
3. **Aggiornamento** — in una copia di prova cambia un dato condiviso. Rigenera e verifica tutte le viste interessate, comprese eccezioni per mercato. Accertati che il dato vecchio scompaia e che le traduzioni da rivedere siano individuate. Escludi le modifiche di prova dalla consegna.
4. **Distribuzione** — se disponibile un server autorizzato, verifica stato, tipo di contenuto, cache, collegamenti, robots, sitemap, canonical, hreflang e dati strutturati. Confronta byte trasferiti e richieste in condizioni ripetibili. Distingui prove locali da quelle in produzione.

Riporta per lingua quante coppie sono attese e verificate, problemi, test saltati e motivi. Per misurare nel tempo la presenza nelle risposte AI, se richiesto, fissa un insieme di domande per mercato e ripeti con data, prodotto, modello e condizioni note. Conta separatamente menzioni corrette e citazioni con link sul totale delle prove valide. Distingui errori di esecuzione e astensioni. Non dedurre causalità da un confronto prima/dopo.

## Anti-cloaking

Per ogni lingua prova una coppia rappresentativa per ciascun modello di pagina e regola di routing, includendo i percorsi commerciali. Sul server autorizzato:

1. Per ciascun URL ripeti la richiesta anonima con User-Agent da browser e da crawler di prova. Tieni uguali lingua, formato richiesto, cookie assenti e condizioni di rete. Registra stato HTTP, catena dei redirect, destinazione, testo principale e link di azione. Ripeti in ordine inverso per scoprire variazioni dovute alla cache.
2. Confronta a parità di URL le risposte e il contenuto visibile dopo il rendering. Controlla poi tra le due viste prezzi, condizioni, disponibilità e possibilità di agire. Sono ammesse presentazioni diverse e testi sintetici fedeli. Segnala contenuti sostanziali riservati ai bot, testo occultato per influenzare i motori o deviazioni ingannevoli. Distingui limiti di accesso e protezioni antiabuso dalle manipolazioni editoriali.
3. Ispeziona, dove accessibili, regole di server, middleware, CDN e cache che differenziano il traffico. Cambiare User-Agent non simula un crawler verificato. Riporta campione, differenze e limiti. Se disponi solo di file statici, indica «comportamento del server non verificato». Non dichiarare superata la verifica se restano discrepanze sostanziali inspiegate.
