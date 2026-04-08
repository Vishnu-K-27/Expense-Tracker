"""
Base Controller — URL Registration
------------------------------------
This is the SINGLE place where all API endpoints are registered.
The root urls.py simply includes this file.

URL Structure:
    /api/expenses/              → expense_list       (GET, POST)
    /api/expenses/<id>/         → expense_detail     (GET, PATCH, DELETE)
    /api/expenses/categories/   → category_list      (GET)
    /api/expenses/export/csv/   → export_csv         (GET)
    /api/budgets/               → budget_list        (GET, POST)
    /api/budgets/<id>/          → budget_detail      (GET, PATCH, DELETE)
    /api/summary/               → summary            (GET)
"""
from django.urls import path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from Expense.Controllers.expense_controller import (
    expense_list,
    expense_detail,
    category_list,
    export_csv,
)
from Expense.Controllers.budget_controller import budget_list, budget_detail
from Expense.Controllers.summery_controller import summary
from Expense.Controllers.auth_controller    import (
    register,login,refresh, logout, me, change_password_view,
)


urlpatterns = [
     # ── Auth ──────────────────────────────────────────────────
    path("auth/register/",        register,                      name="auth-register"),
    path("auth/login/",           login,                         name="auth-login"),
    path("auth/refresh/",         refresh,                      name="auth-refresh"),
    path("auth/logout/",          logout,                        name="auth-logout"),
    path("auth/me/",              me,                            name="auth-me"),
    path("auth/change-password/", change_password_view,          name="auth-change-password"),
    # ── Expenses ─────────────────────────────────────────────
    path("expenses/",                expense_list,    name="expense-list"),
    path("expenses/<int:pk>/",       expense_detail,  name="expense-detail"),
    path("expenses/categories/",     category_list,   name="expense-categories"),
    path("expenses/export/csv/",     export_csv,      name="expense-export-csv"),

    # ── Budgets ───────────────────────────────────────────────
    path("budgets/",                 budget_list,     name="budget-list"),
    path("budgets/<int:pk>/",        budget_detail,   name="budget-detail"),

    # ── Summary ───────────────────────────────────────────────
    path("summary/",                 summary,         name="summary"),
]