# pw-musicisti

Web app (PWA) per musicisti che vogliono trovarsi: profilo, annunci, ricerca con filtri,
chat interna e notifiche. Project work ITS Olivetti, 2° anno.

> `pw-musicisti` è un **nome in codice**: il nome commerciale verrà scelto più avanti
> (vedi [Cambiare nome all'app](#cambiare-nome-allapp)).

| | Tecnologia |
|---|---|
| Back-end | Python 3.13, Django 6, Django REST Framework, drf-spectacular |
| Database | PostgreSQL 17 (SQLite in automatico se si lavora senza Docker) |
| Tempo reale | Django Channels + Redis (WebSocket) |
| Front-end | SvelteKit 3 / Svelte 5 come SPA installabile (PWA) |
| Ambiente | Docker + docker-compose, GitHub Actions per la CI |

---

## Avvio rapido (con Docker) – consigliato

Serve solo [Docker Desktop](https://www.docker.com/products/docker-desktop/).

```bash
cp .env.example .env
docker compose up --build
```

| Indirizzo | Cosa c'è |
|---|---|
| <http://localhost:5173> | l'app (front-end) |
| <http://localhost:8000/api/docs/> | documentazione delle API (Swagger) |
| <http://localhost:8000/admin/> | pannello di amministrazione Django |

La home mostra "API Django: ok" e "WebSocket: ok" se tutto è collegato.

Comandi utili (in un secondo terminale):

```bash
docker compose exec backend python manage.py createsuperuser    # utente per /admin
docker compose exec backend python manage.py makemigrations     # dopo aver cambiato un modello
docker compose exec backend pytest                              # test del back-end
docker compose down                                             # spegne tutto (i dati restano)
docker compose down -v                                          # spegne e CANCELLA il database
```

## Avvio senza Docker

Utile per lavorare su una parte sola. Senza `POSTGRES_HOST` e `REDIS_URL` il back-end
usa SQLite e un channel layer in memoria: non serve installare nient'altro.

**Back-end** (terminale 1):

```bash
cd backend
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
python manage.py migrate
python manage.py runserver
```

**Front-end** (terminale 2):

```bash
cd frontend
npm install
npm run dev
```

Il server di Vite inoltra `/api` e `/ws` a `localhost:8000`, quindi si apre solo <http://localhost:5173>.

---

## Struttura

```
pw-musicisti/
├─ docker-compose.yml        avvia db, redis, backend, frontend      ← custode infrastruttura
├─ .env.example              variabili d'ambiente (copiare in .env)
├─ .github/
│  ├─ CODEOWNERS             chi fa la review di quale cartella
│  ├─ pull_request_template.md
│  ├─ ISSUE_TEMPLATE/        user story e bug
│  └─ workflows/ci.yml       test automatici su ogni PR
├─ docs/
│  ├─ glossario.md           i nomi da usare ovunque
│  ├─ decisioni.md           registro delle decisioni
│  ├─ api-contratti.md       gli endpoint, scritti PRIMA del codice  ← custode contratto API
│  └─ regole-git.md          branch, rebase, migrazioni
├─ backend/
│  ├─ config/                settings, url principali, asgi         ← custode infrastruttura
│  ├─ accounts/              utente (login con email)               ← area 1
│  ├─ profiles/              profili, strumenti, generi             ← area 1
│  ├─ ads/                   annunci e risposte                     ← area 2
│  ├─ search/                ricerca e filtri                       ← area 3
│  ├─ chat/                  conversazioni, WebSocket               ← area 4
│  └─ notifications/         notifiche                              ← area 4
└─ frontend/
   ├─ static/                icone e manifest della PWA             ← area 3
   └─ src/
      ├─ app.css             colori e stili comuni                  ← custode front-end base
      ├─ lib/components/     componenti comuni (Header, ...)        ← custode front-end base
      ├─ lib/api/            client.js + un file per area           ← custode contratto API
      ├─ service-worker/     cache offline della PWA                ← area 3
      └─ routes/
         ├─ (auth)/login, registrati, profili/                     ← area 1
         ├─ annunci/                                                ← area 2
         ├─ cerca/  +page.svelte (home)                             ← area 3
         └─ chat/  notifiche/                                       ← area 4
```

Ogni app Django ha già il suo `urls.py` collegato sotto `/api/<app>/`:
per aggiungere un endpoint si lavora **solo dentro la propria cartella**.

`config/` è quella che nel documento di organizzazione chiamavamo `core/`.

## Cosa c'è già e cosa no

Già pronto e testato:
- modello utente personalizzato con login via email (`accounts.User`) e prima migrazione;
- endpoint `GET /api/health/` e `GET /api/accounts/me/`;
- WebSocket di prova `/ws/ping/` (prova che Channels funziona);
- front-end con menu, una pagina segnaposto per ogni schermata, client API, PWA installabile;
- CI con ruff, controlli Django, pytest su PostgreSQL, controllo tipi e build del front-end.

Da fare (è il progetto!): tutti i modelli, gli endpoint e le schermate delle 4 aree,
partendo dai mockup e da `docs/api-contratti.md`.

## Schema del database

Tabelle principali (i nomi sono quelli predefiniti di Django):

| Tabella | Modello | Contenuto |
|---|---|---|
| `accounts_user` | `accounts.User` | Account: `email` unica per il login, password, nome, flag di permessi e date. |
| `profiles_profile` | `profiles.Profile` | Profili: `user_id` → utente, `profile_type` (`artist` / `band`), `display_name`, `bio`, `location`, date. Un utente può avere più profili. |
| `profiles_instrument` | `profiles.Instrument` | Strumenti predefiniti: `name` unico (34 voci caricate con migrazione). |
| `profiles_profile_instruments` | — | Relazione N:N tra profili e strumenti (un profilo può avere 0 o più strumenti). |
| `profiles_genre` | `profiles.Genre` | Generi musicali a due livelli: `name` unico, `parent_id` → genere principale (`NULL` per i 13 generi principali; 36 sottogeneri). |
| `ads_ad` | `ads.Ad` | Annunci: `profile_id` → profilo, `title`, `description`, `project_type` (`stable` / `collaboration` / `event` / `other`), `location`, `is_active`, date. |
| `ads_ad_looking_for_instruments` | — | Relazione N:N tra annunci e strumenti cercati (0 o più). |

Relazioni principali:

```text
accounts_user 1 ── N profiles_profile
profiles_profile N ── N profiles_instrument   (profiles_profile_instruments)
profiles_profile 1 ── N ads_ad
profiles_genre 1 ── N profiles_genre          (parent → sottogeneri)
ads_ad N ── N profiles_instrument             (ads_ad_looking_for_instruments)
```

Le migrazioni in `backend/*/migrations/` sono la fonte di verità: per applicarle
(anche in Docker) si usa `python manage.py migrate`.

## Come si lavora

Il dettaglio è in [`docs/regole-git.md`](docs/regole-git.md). In breve:

1. Ogni lavoro parte da una **issue** sulla board di GitHub Projects.
2. **Prima il contratto**: se serve un endpoint nuovo, si scrive in `docs/api-contratti.md`.
3. Un **branch per feature** (`feature/annunci-creazione`), commit piccoli.
4. `git rebase origin/main` prima della PR e **prima di creare migrazioni**.
5. PR con il modello compilato → CI verde → 1 review (2 per chat, auth, modello dati) → *Rebase and merge*.
6. I nomi vengono dal [glossario](docs/glossario.md).

### Proprietari

Da compilare all'incontro (e da riportare in `.github/CODEOWNERS` con gli username GitHub):

| Area / cappello | Persona |
|---|---|
| Area 1 – account e profili + cappello database | |
| Area 2 – annunci + cappello front-end base | |
| Area 3 – ricerca, home, PWA + cappello infrastruttura | |
| Area 4 – chat e notifiche + cappello contratto API | |

### Prima di aprire una PR

```bash
# back-end
cd backend
ruff check --fix . && ruff format .
python manage.py makemigrations --check
pytest

# front-end
cd frontend
npm run check
npm run build
```

## Cambiare nome all'app

Il nome visibile compare **solo** in tre punti:

1. `APP_NAME` nel file `.env` (back-end; default in `backend/config/settings.py`);
2. `frontend/src/lib/config.js`;
3. `frontend/static/manifest.webmanifest` (`name` e `short_name`).

Per rinominare anche il repository: GitHub → *Settings* → *Repository name*
(i vecchi link vengono reindirizzati), poi ognuno aggiorna il proprio clone con
`git remote set-url origin <nuovo-url>`. Infine si sostituisce `pw-musicisti`
in questo README, in `docker-compose.yml` (`name:`) e in `frontend/package.json`.
