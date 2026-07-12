# LangGraph Template

Template full-stack per costruire applicazioni conversazionali basate su un
grafo multi-agente [LangGraph](https://langchain-ai.github.io/langgraph/),
eseguite localmente tramite [Ollama](https://ollama.com/), con backend
[FastAPI](https://fastapi.tiangolo.com/) e frontend
[Vue 3](https://vuejs.org/). Autenticazione e persistenza delle conversazioni
sono gestite tramite [Supabase](https://supabase.com/).

---

## Scopo

Il progetto fornisce una base pronta all'uso per applicazioni che orchestrano
più agenti LLM in sequenza. Ogni richiesta dell'utente attraversa un grafo di
quattro nodi:

1. **Planner** — analizza la richiesta e definisce come strutturare la
   risposta.
2. **Worker** — sviluppa i contenuti seguendo la struttura del Planner,
   arricchendo il prompt con statistiche del testo calcolate da un tool
   dedicato (`text_statistics`).
3. **Reviewer** — verifica correttezza, coerenza e completezza della risposta.
4. **Finalize** — promuove l'output del Reviewer a risposta finale.

Ogni esecuzione restituisce l'output intermedio di ciascun agente e la risposta
finale, e (se autenticati) salva la conversazione su Supabase con Row Level
Security per utente.

Il template è pensato per essere esteso: nuovi agenti, nuovi tool nel registry,
nuovi provider LLM oltre a Ollama.

---

## Stack tecnologico

### Backend (`backend/`)

| Componente        | Tecnologia                          |
| ----------------- | ----------------------------------- |
| Linguaggio        | Python `>=3.14`                     |
| Package manager   | [uv](https://docs.astral.sh/uv/)    |
| Web framework     | FastAPI                             |
| ASGI server       | Uvicorn (`uvicorn[standard]`)       |
| Orchestrazione    | LangGraph `>=1.2.9`                  |
| LLM runtime       | Ollama (client Python `ollama`)     |
| Persistenza/Auth  | Supabase (REST + Auth via `urllib`) |

### Frontend (`frontend/`)

| Componente       | Tecnologia                          |
| ---------------- | ----------------------------------- |
| Linguaggio       | TypeScript `^5.6`                   |
| Framework        | Vue `^3.5`                          |
| Build tool       | Vite `^6`                           |
| Routing          | vue-router `^4.4`                   |
| State management | Pinia `^2.2`                        |
| Auth client      | `@supabase/supabase-js` `^2.110`    |

### Infrastruttura

- **Supabase** — autenticazione (email/password) e tabella `conversations`.
- **GitHub Actions** — workflow CI minimale (`.github/workflows/ci.yml`).

---

## Struttura del progetto

```
langgraph-template/
├── backend/
│   ├── app/
│   │   ├── main.py                 # App FastAPI ed endpoint HTTP
│   │   ├── core/
│   │   │   ├── auth.py             # Estrazione JWT Supabase dall'header
│   │   │   └── config.py           # Config Supabase (env)
│   │   ├── graph/
│   │   │   ├── workflow.py          # Definizione e compilazione del grafo
│   │   │   ├── state.py             # GraphState (TypedDict)
│   │   │   ├── config.py            # Nomi nodi / workflow
│   │   │   ├── agents/              # planner, worker, reviewer
│   │   │   ├── llm/                 # factory, provider Ollama, config
│   │   │   ├── tools/               # registry + text_statistics
│   │   │   ├── prompts/             # prompt Markdown per ogni agente
│   │   │   └── utils/               # prompt_loader
│   │   └── services/
│   │       └── conversations.py     # CRUD conversazioni su Supabase
│   ├── supabase_schema.sql          # Schema tabella + policy RLS
│   ├── pyproject.toml               # Dipendenze Python
│   └── .env                         # Variabili d'ambiente backend
├── frontend/
│   ├── src/
│   │   ├── main.ts                  # Bootstrap Vue + Pinia + router
│   │   ├── App.vue
│   │   ├── router/                  # Rotte e guard di autenticazione
│   │   ├── stores/                  # Store Pinia (auth, app)
│   │   ├── lib/supabase.ts          # Client Supabase
│   │   └── views/                   # Home, Login, Dashboard
│   ├── package.json
│   ├── vite.config.ts
│   └── .env.local                   # Variabili d'ambiente frontend
├── .github/workflows/ci.yml
├── docs/
└── scripts/
```

---

## Prerequisiti di installazione

Prima di avviare il progetto assicurati di avere installato:

| Requisito     | Versione        | Verifica                | Installazione                                             |
| ------------- | --------------- | ----------------------- | --------------------------------------------------------- |
| **Python**    | `>= 3.14`       | `python3 --version`     | https://www.python.org/downloads/                         |
| **uv**        | recente         | `uv --version`          | `curl -LsSf https://astral.sh/uv/install.sh \| sh`        |
| **Node.js**   | `>= 20`         | `node --version`        | https://nodejs.org/                                       |
| **npm**       | `>= 10`         | `npm --version`         | incluso con Node.js                                       |
| **Ollama**    | recente         | `ollama --version`      | https://ollama.com/download                               |
| **Account Supabase** | —        | —                       | https://supabase.com/ (progetto + URL e anon key)          |

Dopo aver installato Ollama, scarica il modello utilizzato di default:

```bash
ollama pull qwen2.5:3b
```

Assicurati che il servizio Ollama sia in ascolto su `http://localhost:11434`
(si avvia automaticamente con `ollama serve` o all'apertura dell'app Ollama).

---

## Configurazione delle variabili d'ambiente

### Backend — `backend/.env`

```env
OLLAMA_BASE_URL=http://localhost:11434
LLM_PROVIDER=ollama
LLM_MODEL=qwen2.5:3b
SUPABASE_URL=https://<tuo-progetto>.supabase.co
SUPABASE_ANON_KEY=<tua-anon-key>
```

### Frontend — `frontend/.env.local`

```env
VITE_SUPABASE_URL=https://<tuo-progetto>.supabase.co
VITE_SUPABASE_ANON_KEY=<tua-anon-key>
VITE_API_URL=http://localhost:8001
```

> Nota: i file `.env` sono esclusi dal versionamento (`.gitignore`). Usa i
> valori del tuo progetto Supabase.

### Database Supabase

Crea la tabella e le policy di Row Level Security eseguendo il contenuto di
`backend/supabase_schema.sql` nel **SQL Editor** del tuo progetto Supabase.
Lo script crea la tabella `public.conversations` e le policy che garantiscono
a ogni utente l'accesso esclusivamente alle proprie conversazioni.

---

## Installazione e avvio (sequenza cronologica)

Segui i passaggi **in quest'ordine**.

### 1. Clona il repository

```bash
git clone <url-del-repository>
cd langgraph-template
```

### 2. Prepara Ollama

```bash
# Assicurati che il servizio sia attivo
ollama serve            # se non già in esecuzione

# Scarica il modello di default
ollama pull qwen2.5:3b
```

### 3. Configura il database Supabase

Esegui `backend/supabase_schema.sql` nel SQL Editor di Supabase (vedi sezione
[Database Supabase](#database-supabase)).

### 4. Backend — installazione dipendenze e avvio

```bash
cd backend

# Crea l'ambiente virtuale e installa le dipendenze da pyproject.toml
uv sync

# Avvia il server FastAPI sulla porta 8001 (attesa dal frontend)
uv run uvicorn app.main:app --reload --port 8001
```

Il backend sarà disponibile su `http://localhost:8001`.
Documentazione interattiva OpenAPI: `http://localhost:8001/docs`.

Verifica rapida dello stato:

```bash
curl http://localhost:8001/health
# → {"status":"ok"}
```

### 5. Frontend — installazione dipendenze e avvio

In un secondo terminale:

```bash
cd frontend

# Installa le dipendenze Node
npm install

# Avvia il dev server Vite
npm run dev
```

Il frontend sarà disponibile all'indirizzo indicato da Vite (di default
`http://localhost:5173`).

---

## Comandi disponibili

### Backend (dalla cartella `backend/`)

| Comando                                             | Descrizione                                             |
| --------------------------------------------------- | ------------------------------------------------------- |
| `uv sync`                                           | Crea/aggiorna il virtualenv e installa le dipendenze.   |
| `uv run uvicorn app.main:app --reload --port 8001`  | Avvia il server FastAPI in modalità sviluppo (hot reload). |
| `uv run uvicorn app.main:app --port 8001`           | Avvia il server in modalità normale.                    |

### Frontend (dalla cartella `frontend/`)

| Comando           | Descrizione                                              |
| ----------------- | -------------------------------------------------------- |
| `npm install`     | Installa le dipendenze del progetto.                     |
| `npm run dev`     | Avvia il dev server Vite con hot module replacement.     |
| `npm run build`   | Type-check (`vue-tsc`) e build di produzione in `dist/`. |
| `npm run preview` | Serve localmente la build di produzione.                 |

---

## API del backend

Tutti gli endpoint (eccetto `/health`) richiedono un header
`Authorization: Bearer <jwt-supabase>`.

| Metodo   | Endpoint    | Descrizione                                                            |
| -------- | ----------- | --------------------------------------------------------------------- |
| `GET`    | `/health`   | Health check pubblico. Restituisce `{"status":"ok"}`.                 |
| `POST`   | `/graph`    | Esegue il grafo sul messaggio ricevuto e salva la conversazione.      |
| `GET`    | `/history`  | Restituisce le conversazioni dell'utente autenticato (ordine recente). |
| `DELETE` | `/history`  | Elimina tutte le conversazioni dell'utente autenticato.               |

### Esempio di richiesta a `/graph`

```bash
curl -X POST http://localhost:8001/graph \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <jwt-supabase>" \
  -d '{"message": "Spiega cosa è un grafo di stato"}'
```

### Struttura della risposta

```json
{
  "planner": "…output del Planner…",
  "worker": "…output del Worker…",
  "reviewer": "…output del Reviewer…",
  "final_answer": "…risposta finale…"
}
```

---

## Come estendere il template

- **Nuovo agente** — aggiungi un modulo in `backend/app/graph/agents/`, un
  prompt Markdown in `backend/app/graph/prompts/`, quindi registra il nodo e
  gli archi in `backend/app/graph/workflow.py` e i campi in
  `backend/app/graph/state.py`.
- **Nuovo tool** — implementa la classe `Tool`
  (`backend/app/graph/tools/base.py`) e registrala in
  `backend/app/graph/tools/registry.py`.
- **Nuovo provider LLM** — implementa `LLMProvider`
  (`backend/app/graph/llm/base.py`) e aggiungilo alla mappa `_PROVIDERS` in
  `backend/app/graph/llm/factory.py`, selezionandolo tramite la variabile
  `LLM_PROVIDER`.

---

## Continuous Integration

Il workflow `.github/workflows/ci.yml` viene eseguito su ogni `push` e
`pull_request`. Attualmente esegue solo il checkout del codice e costituisce un
punto di partenza da estendere con lint, type-check e test.
