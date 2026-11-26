Quick run instructions (Windows PowerShell)

Backend (Python):

1. Open PowerShell and create a venv:

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. Create a .env or set environment variables. Minimal variables:

```powershell
$env:MONGO_URI = "mongodb://localhost:27017"
$env:SECRET_KEY = "change-this-in-prod"
```

3. Run the backend:

```powershell
python app.py
```

Frontend (Node/Vite):

1. From project root:

```powershell
npm install
npm run dev
```

Notes:

- The backend uses an in-memory data source for questions (no DB needed) but certificates, users and sessions will be persisted to Mongo if `MONGO_URI` is set and Mongo is reachable.
- Authentication helpers provided in `backend/auth.py` are simplified for local testing and not production-ready.
- If you have Clerk JWT setup, the original middleware in `backend/middleware` and `AUTH_SETUP.md` describe how to configure it; this repo uses a simple session token approach when Mongo is available.
