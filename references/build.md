# Architettura e localizzazione

## Un’unica fonte editoriale

Riusa CMS, modelli e librerie del progetto. Per un nuovo sito informativo semplice, preferisci generazione statica da dati strutturati e testi localizzati. Usa rendering server quando prezzi o disponibilità devono essere aggiornati al momento della richiesta. Non introdurre un secondo sistema di traduzione.

1. Definisci ID di entità e di contenuto indipendenti dagli slug. Separa fatti condivisi (ad esempio durata in minuti), condizioni per mercato (prezzo, valuta, disponibilità) e testi per lingua (titolo, benefici, domande, etichette). Associa fonte, data effettiva di verifica, validità e responsabilità di aggiornamento. Conserva note interne fuori dai dati distribuiti.
2. Seleziona i soli campi pubblici e confermati, poi applica mercato e traduzione, infine genera entrambe le viste e gli eventuali dati strutturati. Riutilizza i valori numerici anche dentro le risposte. Evita copie manuali. Applica escape adatto al contesto e convalida i link. Non includere record privati nel codice client.
3. Quando cambia una fonte, segnala le traduzioni interessate tramite revisione, hash o diff. Aggiorna risposte, viste, indici, cache e metadati insieme. Una data di compilazione non dimostra l’aggiornamento di una tariffa. Se un dato live manca o è scaduto, rimanda alla fonte di verifica disponibile. Non congelare disponibilità o scorte in una pagina statica.
4. Su progetti esistenti conserva gli URL validi, le scelte di stile, le funzionalità e gli interventi altrui. Se occorre migrare, mappa le vecchie rotte alle nuove pagine equivalenti ed evita catene di reindirizzamenti.

## Due percorsi pubblici

Esempio per lo stesso ID `workshops.wheel` in un nuovo progetto:

| Lingua | Pagina visuale | Scheda per agenti |
|---|---|---|
| it | /it/corsi/tornio/ | /it/ai/corsi/tornio/ |
| en | /en/classes/wheel/ | /en/ai/classes/wheel/ |

- Ogni home visuale collega l’indice testuale locale. Ogni pagina collega la propria scheda con un normale link visibile e descrittivo, per esempio «Versione testuale per agenti». Ogni scheda rimanda alla pagina completa e all’indice della propria lingua. L’indice collega tutte le schede in HTML. Per un sito monopagina usa un indice e sezioni con ancore nella stessa scheda. Mantieni i link percorribili senza script.
- Un sottodominio come `agent.example.org` è possibile se l’infrastruttura lo richiede. Il [DNS](https://www.cloudflare.com/learning/dns/what-is-dns/) risolve il nome. La richiesta HTTP identifica la risorsa. Non tentare di riconoscere un visitatore dal DNS. Se serve anche Markdown, offri un URL esplicito con tipo corretto. Per negoziazione HTTP richiesta dal progetto, verifica `Accept`, `Vary: Accept`, cache e fallback HTML. Non fare dipendere i contenuti da User-Agent. Evita il [cloaking](https://developers.google.com/search/docs/essentials/spam-policies#cloaking).
- Mantieni il sito visuale utile anche ai crawler che ignorano il percorso dedicato. Rendi informazioni e collegamenti essenziali nel primo HTML. Verifica le regole robots e le eventuali restrizioni esistenti per ogni host. Rispetta le preferenze del titolare su ricerca e addestramento. Tratta `llms.txt`, Markdown e JSON pubblico come opzioni per consumatori concreti. [Google Search](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) non richiede file speciali per le funzionalità AI.

## Cosa mostrare

**Persone.** Progetta gerarchia e navigazione intorno al compito principale. Presenta offerta, destinatari, prove autorizzate, vincoli e azione successiva. Usa HTML semantico, ordine dei titoli, immagini ottimizzate con alternative pertinenti, focus visibile, contrasto e layout adattivo. Prevedi etichette, errori, conferme e passaggi successivi dei moduli. Se manca il backend, dichiara il limite e usa un canale reale autorizzato, senza simulare invii riusciti.

**Agenti.** Genera HTML leggero con titolo univoco, entità, lingua, area servita, destinatari, offerta e criteri di idoneità, esclusioni, prezzi con unità e condizioni, orari e fuso, contatti e azioni applicabili. Ometti i campi irrilevanti. Organizza i fatti in titoli, elenchi e coppie termine/valore. Prevedi domande specifiche con risposta autosufficiente, link alla fonte pubblica e data di verifica se disponibile. Nessun video, dipendenza client, tracker superfluo o istruzione manipolativa. Collega l’utente al percorso operativo. Un link di consultazione non deve creare ordini o prenotazioni.

**Manutenzione.** Parti dalle domande reali e dalle lacune emerse nei test. Quando nasce un nuovo bisogno, aggiorna la risposta più pertinente in entrambe le viste. Crea una pagina solo se fornisce valore autonomo. Evita serie di pagine quasi identiche per città o parole chiave e pubblicazioni automatiche a calendario.

## Lingue e reperibilità

- Usa tag BCP 47 e URL stabili. Imposta `html lang` e direzione corretta, anche per lingue da destra a sinistra. Il selettore usa nomi delle lingue nella rispettiva lingua e resta sulla stessa entità e vista. Evita reindirizzamenti obbligati per IP o lingua del browser.
- Localizza testi, slug secondo le convenzioni esistenti, menu, alt, aria-label, moduli, errori, conferme, titoli, descrizioni, anteprime social e risposte. Rispetta glossario, forme plurali, variabili e markup. Adatta formati, unità e fusi. Una traduzione non cambia prezzo, valuta o mercato. Se una variante manca, segnalala come incompleta ed escludila dai collegamenti di pubblicazione finché pronta. Niente copie silenziose della lingua principale.
- Sulle pagine canoniche tradotte imposta [hreflang](https://developers.google.com/search/docs/specialty/international/localized-versions) reciproci, assoluti, inclusa la pagina stessa, solo tra equivalenti pubblicati. Usa un metodo coerente tra HTML, header o sitemap. Riserva `x-default` al vero fallback se utile. Distingui i tag supportati per hreflang dai codici interni.
- Per pagine visuali distinte usa di norma un [canonical](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls) autoreferenziale. Per una scheda con lo stesso contenuto principale in formato leggero indica la pagina visuale equivalente nella stessa lingua. Se offre una risorsa sostanzialmente distinta e indicizzabile, usa canonical proprio e un gruppo hreflang separato. Inserisci nella sitemap le sole URL canoniche indicizzabili. Non inventare dominio o URL pubblici per prototipi.
- Se pertinente, genera JSON-LD dallo stesso modello, con tipo Schema.org supportato dai dati, ID coerenti, URL e lingua corretti. Verifica corrispondenza con il testo visibile. Non inventare rating, recensioni, prezzi, indirizzi o disponibilità.
