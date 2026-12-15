# Contratti delle API

**Prima il contratto, poi il codice.** Prima di scrivere un endpoint si descrive qui
(con una PR approvata dal custode del contratto API). Da quel momento back-end e
front-end lavorano in parallelo: il front-end può usare dati finti con la stessa forma.

La documentazione *generata* dal codice è su <http://localhost:8000/api/docs/>
(Swagger). Questo file invece è l'accordo scritto *prima*.

## Convenzioni

- Tutti gli URL iniziano con `/api/` e finiscono con `/`.
- Risorse al plurale e in inglese, come nel glossario: `/api/ads/`, `/api/profiles/`.
- JSON in `snake_case`: `created_at`, `project_type`.
- Date in ISO 8601: `"2027-01-10T18:30:00+01:00"`.
- Autenticazione: sessione Django (cookie) + header `X-CSRFToken` per le richieste che modificano dati.
- Errori di validazione: `400` con `{ "campo": ["messaggio"] }`; non autenticato `401/403`; non trovato `404`.
- Elenchi paginati: `{ "count": 42, "next": "...", "previous": null, "results": [ ... ] }`.

## Modello per un endpoint

```
### <METODO> /api/<percorso>/
Area: N – nome · Stato: bozza | approvato | implementato
Chi può chiamarlo: tutti | utenti collegati | solo il proprietario
Parametri query: ...
Corpo della richiesta:
  { ... }
Risposta 200/201:
  { ... }
Errori: ...
Usato da (schermata): ...
```

---

## Già implementati nello scheletro

### GET /api/health/
Area: infrastruttura · Stato: implementato · Chi: tutti
Risposta 200: `{ "status": "ok", "app": "App Musicisti" }`

### GET /api/accounts/me/
Area: 1 – account · Stato: implementato · Chi: utenti collegati
Risposta 200: `{ "id": 1, "email": "mario@example.com", "first_name": "Mario", "last_name": "Rossi" }`
Errori: 403 se non collegato.

### WebSocket /ws/ping/
Area: 4 – chat · Stato: implementato (solo prova)
Alla connessione: `{ "type": "welcome", "message": "connesso" }`; a ogni messaggio inviato risponde con `{ "type": "echo", "message": <quello inviato> }`.

---

## Area 1 – Account e profili
<!-- POST /api/accounts/register/, POST /api/accounts/login/, POST /api/accounts/logout/,
     GET/PATCH /api/profiles/me/, GET /api/profiles/<id>/ ... -->

## Area 2 – Annunci
<!-- GET/POST /api/ads/, GET/PATCH/DELETE /api/ads/<id>/, POST /api/ads/<id>/applications/ ... -->

## Area 3 – Ricerca e home
<!-- GET /api/search/profiles/?instrument=&genre=&level=&area= ... -->

## Area 4 – Chat e notifiche
<!-- GET /api/chat/conversations/, WebSocket /ws/chat/<id>/, GET /api/notifications/ ... -->
