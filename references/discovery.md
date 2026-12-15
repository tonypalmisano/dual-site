# Analisi iniziale e ripresa del lavoro

## Seleziona il percorso

Leggi prima le istruzioni locali e la richiesta. Individua il sito pertinente nella cartella di lavoro. Se ci sono più siti e manca un criterio per scegliere, chiedi quale trattare. Con il solo comando avvia l’analisi e proponi il percorso. Verifica e progettazione restano tali anche quando trovi codice modificabile.

- **Nuovo sito** — in assenza di contenuti reali, usa i materiali del cliente e avvia l’intervista sui campi scoperti. Un tema dimostrativo non identifica l’attività.
- **Sito in sviluppo** — precompila dal codice corrente, comprese le modifiche locali. Distingui contenuti effettivi, bozze, dati dimostrativi e percorsi non ancora collegati. Completa le due viste nel progetto secondo l’incarico.
- **Sito esistente** — confronta le pagine disponibili con le sorgenti accessibili. Preserva URL, design e funzionalità. Aggiungi le viste mancanti. Se hai solo il sito pubblico, segnala ciò che puoi dedurre e i limiti di accesso per l’integrazione.
- **Viste già presenti** — riesegui l’analisi a ogni invocazione. Confronta contenuti, traduzioni e scelte salvate con lo stato corrente. Usa il diff se conosci la revisione precedente, altrimenti controlla l’intera mappa. Rigenera e verifica le parti interessate e le relative dipendenze. Non installare monitoraggi o hook in automatico.

## Precompila prima di chiedere

1. Esamina documentazione pertinente, manifest, routing, configurazione delle lingue, componenti usati, pagine, cataloghi, file di traduzione e dati pubblici del CMS accessibile. Controlla home, servizi, prezzi, FAQ, contatti, moduli, selettori, metadati e dati strutturati. Confronta con il risultato renderizzato quando disponibile. Evita segreti, contatti privati, log e archivi clienti.
2. Associa ogni campo del questionario pertinente a valore, fonte precisa (percorso e chiave o URL), stato e ambito. Distingui dichiarazioni dell’utente, osservazioni, deduzioni, dati mancanti e conflitti. Rispetta le correzioni dell’utente. Se codice e produzione divergono, separa ciò che è in sviluppo da ciò che è già online.
3. Riassumi le scoperte in poche righe. Fai solo domande che incidono sull’incarico. Non usare dati fittizi, testi ereditati dal tema o esempi della skill come prove aziendali.

## Tre decisioni distinte

**Lingue.** Confronta lingue abilitate nel routing o CMS, pagine raggiungibili, contenuti tradotti e selettore. Controlla anche lingua predefinita e fallback. Un catalogo isolato, un locale disabilitato o una pagina che ripete la lingua di fallback non provano che la traduzione sia attiva. Segnala separatamente eventuali lingue parziali e le pagine mancanti. Distingui lingua sorgente, lingua principale e varianti regionali.

- Se non rilevi alcuna lingua utilizzabile, chiedi all’utente di indicare lingue desiderate e principale. Con una lingua rilevata, indicagliela e chiedi se mantenerla da sola o quali altre aggiungere.
- Con più lingue, elenca quelle attive e chiedi «Quali altre lingue vuoi aggiungere, se ce ne sono?». Se la principale resta ambigua, chiedi anche quale usare. Non richiedere l’elenco da zero. Non rimuovere lingue per omissione.
- Applica solo aggiunte esplicitamente scelte. Una richiesta come «conserva le lingue attuali» o «aggiungi il francese» risolve la domanda. Anche una delega generale sulle decisioni tecniche lascia la scelta di nuove lingue all’utente. Il silenzio non autorizza traduzioni aggiuntive. Continua intanto sulle lingue attive. Nelle riprese dello stesso incarico rispetta la risposta già data. Per un nuovo brief riapri la scelta delle aggiunte.

**Target commerciale.** Ricava segmenti, ruoli, aree geografiche e bisogni da offerta, testi, casi reali e percorsi di acquisto. Riporta gli indizi più utili. Se è una deduzione, proponila espressamente all’utente perché possa confermarla, arricchirla o sostituirla. Se mancano indizi, chiedi il pubblico desiderato. Mantieni provvisori i contenuti che dipendono da un segmento incerto. Se l’utente lo ha già definito, usalo direttamente. Propaga eventuali correzioni a offerta, messaggi, domande e percorsi di entrambe le viste.

**Obiettivi strategici.** Usa le priorità esplicite del brief. In alternativa cerca segnali coerenti tra proposta di valore, azioni prominenti e loro destinazione effettiva. Un calendario collegato da tutte le pagine dei servizi può sostenere l’obiettivo di ottenere appuntamenti. Un link generico «Contatti» da solo è debole. Riepiloga un obiettivo ben sostenuto come deduzione e procedi senza chiederne la conferma. Se segnali assenti o contrastanti lasciano più priorità plausibili, chiedi quale risultato conta di più. Non inventare obiettivi numerici o decisioni di espansione.

## Continuità del brief

Per incarichi di implementazione o aggiornamento riusa la sede privata del brief di progetto, se disponibile. Altrimenti, in un repository Git scrivibile, usa una nota locale non versionata nel percorso restituito da `git rev-parse --git-path dual-site/brief.md` se esterno all’output pubblico. Nei monorepo separa i siti per percorso relativo. Se non esiste una sede privata idonea, restituisci il riepilogo riutilizzabile in chat. Per richieste di sola analisi o progettazione non scrivere note salvo richiesta.

Conserva solo scelte utili, fonti, stato, revisioni e punti aperti. Separa target confermato da ipotesi e lingue attive da aggiunte richieste. Rileggi le fonti quando cambiano, preserva le annotazioni dell’utente e aggiorna solo il perimetro interessato. Comunica dove hai salvato la nota. Non esportarla nel sito né usarla come fonte pubblica.
