# Registro delle decisioni

Ogni decisione importante si scrive qui, anche se sembra ovvia: tra due mesi
nessuno si ricorderà perché si è scelto così (e all'esame ve lo chiederanno).

Modello per ogni decisione:

```
## D-00X – Titolo breve
Data: gg/mm/aaaa · Decisa da: tutti / nomi
Contesto: qual era il problema
Opzioni: A) ... B) ...
Decisione: ...
Conseguenze: cosa cambia nel database / nelle API / nelle schermate
```

---

## D-001 – Un solo repository per back-end e front-end
Data: 15/12/2026 · Decisa da: tutti
Contesto: in 4 persone, con funzionalità che toccano sia API sia schermate.
Opzioni: A) due repository separati · B) un unico repository (monorepo)
Decisione: B.
Conseguenze: un solo posto per issue, PR e board; un unico `docker-compose.yml`;
una funzionalità completa sta in una sola PR.

## D-002 – Login con email, modello utente personalizzato
Data: 15/12/2026 · Decisa da: da confermare
Contesto: Django di default usa lo username; cambiarlo dopo la prima migrazione è molto difficile.
Decisione: `accounts.User` senza username, si accede con l'email. Creato prima di ogni altra migrazione.
Conseguenze: nel codice si usa sempre `get_user_model()` o `settings.AUTH_USER_MODEL`, mai `django.contrib.auth.models.User`.

## D-003 – Nome dell'app provvisorio
Data: 15/12/2026 · Decisa da: tutti
Contesto: "Bandly" è già usato da un'altra app italiana per band.
Decisione: nome in codice del repo `pw-musicisti`; il nome visibile è una costante da cambiare in 3 punti (vedi README).

## Da decidere (incontro del 15/12)
- [ ] D-004 Band: profilo a sé o gruppo con membri collegati?
- [ ] D-005 Account e profili: uno o più profili per account?
- [ ] D-006 Risposta a un annuncio: chat subito o candidatura?
- [ ] D-007 Livello: per strumento o per persona? Scala?
- [ ] D-008 Distanza: km (coordinate) o provincia/comune?
- [ ] D-009 Filtri età e sesso: sì o no?
- [ ] D-010 Liste di strumenti e generi: quante voci?
