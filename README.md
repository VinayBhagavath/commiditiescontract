# ClauseGuard

Full-stack **ClauseGuard** app: Next.js 15 frontend and FastAPI backend for oil & gas contract analysis.

Live analysis uses the **Hugging Face Inference API** with an open chat model (default **Qwen2.5-7B-Instruct**). Demo reports work without any API token.

## Prerequisites

- Python 3.10+
- Node.js 20+
- Optional: Hugging Face token with Inference access for your chosen model

## Backend

```powershell
cd backend
python -m venv venv
.\venv\Scripts\pip install -r requirements.txt
copy .env.example .env
# Set HUGGINGFACE_API_TOKEN in .env for real LLM analysis
```

Recommended on Windows (binds to `127.0.0.1` only):

```powershell
.\run_dev.ps1
```

Or manually:

```powershell
$env:PYTHONPATH="."
.\venv\Scripts\python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

### Windows: `WinError 10013` (socket access denied)

That usually means the chosen **port cannot be bound** (reserved by another program, Hyper-V/Docker port exclusion, firewall, or antivirus).

1. **Use another port** (example `8080`):

   ```powershell
   .\run_dev.ps1 -Port 8080
   ```

   Then point the frontend at the same port: in `frontend/.env.local` set  
   `NEXT_PUBLIC_API_URL=http://127.0.0.1:8080`

2. **See if something already uses the port:**

   ```powershell
   netstat -ano | findstr :8000
   ```

3. **See if Windows reserved a port range** (common with WSL/Hyper-V):

   ```powershell
   netsh interface ipv4 show excludedportrange protocol=tcp
   ```

   If `8000` falls inside an excluded range, pick a port **outside** those ranges.

4. **Firewall:** allow `python.exe` / your venv’s `python.exe` for private networks, or temporarily test with the firewall off to confirm.

## Frontend

```powershell
cd frontend
copy .env.local.example .env.local
npm install
npm run dev
```

If you changed the API port, edit `frontend/.env.local` so `NEXT_PUBLIC_API_URL` matches (e.g. `http://127.0.0.1:8080`).

Open **[http://localhost:3000](http://localhost:3000)** for the website. The API defaults to **[http://127.0.0.1:8000](http://127.0.0.1:8000)** (opening `/` there shows a short note; the UI is always on port **3000**).

## Docker

Optional PostgreSQL:

```bash
docker compose up -d db
```

Set `DATABASE_URL=postgresql://clauseguard:clauseguard@localhost:5432/clauseguard` in `backend/.env` if you use Postgres instead of SQLite.

## Project layout

- `backend/app` — FastAPI, SQLAlchemy models, Hugging Face LLM client, taxonomy JSON, demo data
- `frontend/app` — App Router pages: landing, upload, report, dashboard, demo

This tool is for education and drafting assistance only; it is not legal advice.