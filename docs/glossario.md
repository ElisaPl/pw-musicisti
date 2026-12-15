# Glossario

Gli stessi termini si usano **ovunque**: nelle discussioni, nelle issue, nei modelli Django,
negli endpoint e nelle cartelle del front-end. Se serve un termine nuovo, si aggiunge qui
con una PR **prima** di usarlo nel codice.

Convenzione: nel codice back-end i nomi sono in inglese (colonna "Nel codice"),
nelle pagine e negli URL del front-end in italiano.

| Termine | Nel codice | Definizione | Da decidere |
|---|---|---|---|
| Account / Utente | `User` | La persona che si registra e accede con email e password. | — |
| Profilo | `Profile` | Come un utente si presenta agli altri: strumenti, generi, livello, zona, presentazione, link. | Uno o più per account? |
| Band | `Band` | Un gruppo musicale presente nell'app. | Profilo a sé o gruppo con membri? |
| Strumento | `Instrument` | Uno strumento musicale (o la voce) da una lista predefinita. | Lista e famiglie |
| Livello | `level` | Quanto bene un musicista suona uno strumento. | Per strumento o per persona? Scala? |
| Genere | `Genre` | Lo stile musicale, a due livelli (macro-genere e sottogenere). | Quanti? |
| Zona | `Area` / `location` | Dove si trova un profilo o dove si cerca, per calcolare la distanza. | Comune con km o provincia? |
| Annuncio | `Ad` | Una richiesta pubblicata da un profilo per cercare un musicista o una band. | Scade dopo un certo tempo? |
| Tipo di progetto | `project_type` | Per cosa si cerca: stabile, collaborazione/turnista, evento, altro. | — |
| Risposta / Candidatura | `Application` | Il gesto con cui un profilo si propone per un annuncio. | Apre una chat o resta una candidatura? |
| Conversazione | `Conversation` | Lo scambio di messaggi tra due profili. | Nasce solo da un annuncio? |
| Messaggio | `Message` | Un singolo testo inviato in una conversazione. | — |
| Notifica | `Notification` | Un avviso per un evento che riguarda il profilo. | Quali tipi nell'MVP? |
