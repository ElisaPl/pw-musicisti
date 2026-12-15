# Regole di Git

## Impostazioni del repository (le fa una volta il custode infrastruttura)

Su GitHub → *Settings*:
- **General → Pull Requests**: lasciare attivo solo *Allow rebase merging*
  (disattivare merge commit e squash) e attivare *Automatically delete head branches*.
- **Branches → Add rule** su `main`:
  - *Require a pull request before merging* → 1 approvazione, *Require review from Code Owners*;
  - *Require status checks to pass* → `backend` e `frontend` (la CI);
  - *Require linear history*;
  - *Do not allow bypassing the above settings*.

## Nomi dei branch

```
feature/<area>-<cosa>     feature/annunci-creazione
fix/<cosa>                fix/login-password-errata
docs/<cosa>               docs/contratto-chat
chore/<cosa>              chore/aggiorna-django
```

## Il giro completo di una modifica

```bash
git switch main
git pull --rebase
git switch -c feature/annunci-creazione

# ... lavoro, commit piccoli e frequenti ...
git add -p
git commit -m "Annunci: modello Ad e serializer"

# prima di aprire la PR (e ogni volta che main va avanti):
git fetch origin
git rebase origin/main
git push -u origin feature/annunci-creazione     # dopo un rebase: git push --force-with-lease
```

Poi si apre la PR su GitHub, si compila il modello, si aspetta la CI verde e la review.

## Messaggi di commit

Al presente, che cosa fa il commit, con l'area davanti:
`Profili: aggiunge il campo livello agli strumenti` — non `fix`, `modifiche`, `aaa`.

## Migrazioni Django (il conflitto più comune)

1. `git rebase origin/main` **prima** di `python manage.py makemigrations`.
2. Una sola persona per volta tocca le migrazioni di un'app (di solito il proprietario).
3. Se due migrazioni entrano in conflitto: cancellate la **vostra** migrazione non ancora unita,
   rifate il rebase e rigeneratela. Mai modificare una migrazione già su `main`.

## Regole d'oro

- Mai lavorare direttamente su `main`.
- PR piccole: idealmente meno di 400 righe cambiate.
- Review: 1 approvazione; 2 per chat, autenticazione e modello dati.
- I file condivisi (settings, `package.json`, modello utente, `client.js`) li cambia il custode,
  o con una PR piccola e separata.
- Mai committare `.env`, password, token.
