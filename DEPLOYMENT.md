# Expense Tracker — Deployment Guide

Scope of this guide: **Backend (Django + PostgreSQL)**, **Web (React/Vite)**, and
**Mobile (Android only — no iOS)**, plus GitHub Actions CI/CD for all three.

Repo layout this guide assumes:

```
Expense-Tracker/
├── backend/          # Django REST API
├── web/               # React/Vite web app
├── mobile/            # Expo/React Native app (Android only) — create when ready
├── .github/workflows/
└── DEPLOYMENT.md
```

---

## 0. Recommended services

| Piece            | Service            |
|-------------------|--------------------|
| Source control    | GitHub             |
| Backend hosting   | Render (Web Service) |
| Database          | Render PostgreSQL  |
| Web hosting       | Vercel             |
| Mobile builds     | Expo EAS (Android)  |
| CI                | GitHub Actions      |

---

## 1. Backend — make it production-ready

The code changes below are **already applied** in `backend/`:

- `expense_tracker/settings.py` — switched from MySQL to **PostgreSQL**, reading
  a `DATABASE_URL` env var in production (via `dj-database-url`) and falling back to
  `DB_NAME`/`DB_USER`/`DB_PASSWORD`/`DB_HOST`/`DB_PORT` for local dev.
- Added `whitenoise` middleware + `STATIC_ROOT`/`STORAGES` so static files serve
  correctly under Gunicorn without a separate static file host.
- `expense_tracker/requirements.txt` — added `psycopg2-binary`, `gunicorn`,
  `whitenoise`, `dj-database-url`; removed `mysqlclient`.
- `build.sh` at the repo root of `backend/` — installs deps, runs `collectstatic`,
  runs `migrate`. This is the Render build command.
- `.env.example` — documents every variable, local and production.

### 1.1 Local setup (PostgreSQL)

```bash
cd backend
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r expense_tracker/requirements.txt
cp ../.env.example .env         # or backend/.env — wherever manage.py looks for it
# edit .env: set DB_NAME, DB_USER, DB_PASSWORD to your local Postgres
python manage.py migrate
python manage.py runserver
```

Make sure PostgreSQL is running locally and the database in `DB_NAME` exists:
```bash
createdb expense_tracker
```

### 1.2 Push to GitHub

```bash
cd Expense-Tracker
git init
git add .
git commit -m "Expense Tracker: backend + web, PostgreSQL, deployment config"
git remote add origin <YOUR_GITHUB_REPO_URL>
git branch -M main
git push -u origin main
```

`.gitignore` at the repo root already excludes `.env`, `venv/`, `node_modules/`,
`staticfiles/`, and mobile build artifacts — never commit `.env`.

### 1.3 Create the database on Render

1. Render dashboard → **New → PostgreSQL**
2. Name it (e.g. `expense-tracker-db`), choose a region close to you
3. Once created, copy the **Internal Database URL** (you'll paste it as `DATABASE_URL`
   on the backend service in the same region — internal URL is faster and free)

### 1.4 Deploy the Django backend on Render

1. Render dashboard → **New → Web Service** → connect your GitHub repo
2. **Root Directory:** `backend`
3. **Build Command:** `./build.sh`
4. **Start Command:** `gunicorn expense_tracker.wsgi:application`
5. **Environment variables:**

   | Key | Value |
   |---|---|
   | `SECRET_KEY` | generate one (e.g. `python -c "import secrets; print(secrets.token_urlsafe(50))"`) |
   | `DEBUG` | `False` |
   | `ALLOWED_HOSTS` | `expense-tracker-api.onrender.com` (your actual Render hostname) |
   | `DATABASE_URL` | the Internal Database URL from step 1.3 |
   | `CORS_ALLOWED_ORIGINS` | `https://your-web-app.vercel.app` |
   | `PAGE_SIZE` | `20` |

6. Deploy. Render will run `build.sh` (installs deps → collectstatic → migrate) then
   start Gunicorn.
7. Verify: `https://expense-tracker-api.onrender.com/api/summary/` should return a
   `401 Unauthorized` (that's correct — it means the API is up and auth is enforced).

---

## 2. Web frontend — deploy to Vercel

No code changes were needed here beyond what already exists — the app already reads
its API URL from `VITE_API_BASE_URL`, so switching environments is just an env var.

### 2.1 Local

```bash
cd web
npm install
cp .env.example .env    # VITE_API_BASE_URL=http://127.0.0.1:8000/api
npm run dev
```

### 2.2 Deploy

1. Vercel dashboard → **Add New → Project** → import the same GitHub repo
2. **Root Directory:** `web`
3. Framework preset: Vite (auto-detected)
4. **Environment variable:**

   | Key | Value |
   |---|---|
   | `VITE_API_BASE_URL` | `https://expense-tracker-api.onrender.com/api` |

5. Deploy. Vercel redeploys automatically on every push to `main` from here on.
6. Go back to Render and update `CORS_ALLOWED_ORIGINS` to your real Vercel URL once
   you have it, then redeploy the backend (env var changes require a redeploy).

---

## 3. Mobile — Android only, via Expo

Your uploaded project does **not** yet contain a mobile app — `web/` is a browser
React app, which cannot be submitted to Google Play as-is. This section is what to
do when you build the Android app; it reuses the exact same Django API.

### 3.1 Create the Expo project

```bash
cd Expense-Tracker
npx create-expo-app@latest mobile
cd mobile
npm install axios @react-navigation/native @react-navigation/native-stack
```

Point it at your API the same way the web app does — one env value:

```
# mobile/.env
EXPO_PUBLIC_API_BASE_URL=https://expense-tracker-api.onrender.com/api
```

Never use `localhost`/`127.0.0.1` in the mobile app once it's not running in a
simulator on the same machine as the API — a physical phone's `localhost` is the
phone itself, not your computer.

The mobile app should call the same endpoints your web app already uses:
`/api/auth/register/`, `/api/auth/login/`, `/api/auth/refresh/`, `/api/auth/logout/`,
`/api/auth/me/`, `/api/expenses/`, `/api/budgets/`, `/api/summary/`.

### 3.2 Configure `app.json` for Android

```json
{
  "expo": {
    "name": "Expense Tracker",
    "slug": "expense-tracker",
    "version": "1.0.0",
    "android": {
      "package": "com.yourname.expensetracker",
      "versionCode": 1
    }
  }
}
```

### 3.3 Build an Android app bundle with EAS

```bash
npm install -g eas-cli
eas login
cd mobile
eas build:configure
eas build --platform android --profile production
```

This produces an `.aab` (Android App Bundle) — the format Google Play requires for
new apps. No Mac or Android Studio needed; the build runs in Expo's cloud.

### 3.4 Publish to Google Play

1. Create a **Google Play Console** account (one-time developer fee)
2. Create the app entry: name, icon, screenshots, description, category,
   content rating, privacy policy URL, contact info
3. Upload the `.aab` (either manually downloaded from the EAS build, or via):
   ```bash
   eas submit --platform android
   ```
4. Submit for review

### 3.5 Mobile GitHub Actions

`.github/workflows/mobile.yml` is already included as a template — it builds the
Android `.aab` via EAS whenever you manually trigger it (`workflow_dispatch`) or push
to `main` under `mobile/`. It deliberately does **not** auto-submit to Google Play —
add `eas submit` to it yourself once you're comfortable automating releases.

Required GitHub secret:

| Secret | Where to get it |
|---|---|
| `EXPO_TOKEN` | Expo dashboard → Access Tokens |

---

## 4. GitHub Actions — what's included

| Workflow | Triggers on | Does |
|---|---|---|
| `.github/workflows/backend.yml` | PR/push touching `backend/` | Spins up Postgres, installs deps, `manage.py check`, `migrate`, `test` |
| `.github/workflows/web.yml` | PR/push touching `web/` | `npm ci`, lint (if present), `npm run build` |
| `.github/workflows/mobile.yml` | manual, or push touching `mobile/` | EAS Android build (no auto-submit) |

These are **CI gates**, not deploy triggers — actual deployment happens via:
- **Render** — auto-deploys on push to `main` once the GitHub repo is connected
- **Vercel** — same, auto-deploys on push to `main`
- **Google Play** — manual `eas submit`, on purpose, so a bad commit can't ship an
  app update to users automatically

### Recommended flow

```
feature/* branch → Pull Request → GitHub Actions (backend.yml / web.yml run)
     → merge to main → Render + Vercel auto-deploy
     → mobile: manually run mobile.yml when you want a new Android build
```

### GitHub Secrets to set (repo → Settings → Secrets and variables → Actions)

| Secret | Used by |
|---|---|
| `EXPO_TOKEN` | mobile.yml |

(`SECRET_KEY`/`DATABASE_URL`/`CORS_ALLOWED_ORIGINS` live on **Render**, not GitHub —
GitHub Actions only runs tests against a throwaway CI database, it never touches
production.)

---

## 5. Order to actually do this in

1. Get PostgreSQL working locally, confirm `python manage.py migrate` + `runserver` work
2. Push repo to GitHub (backend + web, this `DEPLOYMENT.md`, `.gitignore`)
3. Create Render PostgreSQL → deploy backend → verify `/api/` responds
4. Deploy `web/` to Vercel with `VITE_API_BASE_URL` pointed at Render
5. Update `CORS_ALLOWED_ORIGINS` on Render to the real Vercel URL, redeploy backend
6. Confirm GitHub Actions (`backend.yml`, `web.yml`) pass on a test PR
7. Build the Expo mobile app, point it at the same Render API
8. `eas build --platform android`, test the `.aab`, then Google Play submission
9. Only then wire up `mobile.yml` for automated builds
