# Expense Tracker — Frontend

React + Vite frontend for the Django REST Expense Tracker API.

## Stack
- React 19 + Vite
- React Router v7
- Axios (with automatic JWT attach + refresh-on-401)
- Tailwind CSS v4
- Recharts (dashboard chart)
- React Hook Form

## Setup

```bash
npm install
cp .env.example .env   # point VITE_API_BASE_URL at your Django backend
npm run dev
```

Default expects the backend at `http://127.0.0.1:8000/api`.

## What's implemented (Steps 8 & 9 + full app)
- Vite project foundation, Tailwind, routing, centralized Axios instance, env config
- Full JWT auth flow: Register, Login, AuthContext, protected routes, silent token refresh on 401, Logout
- Layout: Sidebar + Header, responsive (mobile drawer nav)
- Dashboard: summary cards, category donut chart, budget progress bar, recent expenses
- Expenses: list with server-side filters (category/month/year), add/edit/delete, CSV export
- Budgets: list, add/edit/delete, one budget per (year, month)
- Settings: user info, change password

## Notes
- The frontend never computes totals or filters expenses locally — it always defers to the Django API,
  matching the architecture agreed on for this project.
- `services/api.js` is the only place that knows about auth headers and token refresh; every other
  service (`authService`, `expenseService`, `budgetService`, `summaryService`) goes through it.
