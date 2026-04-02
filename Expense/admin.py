from django.contrib import admin
from Expense.Models.expense import Expense, Category
from Expense.Models.budget import Budget


# ── Expense Admin ─────────────────────────────────────────────

@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):

    # columns shown in the list view
    list_display   = ["id", "description", "amount", "category", "date", "created_at"]

    # clickable link column
    list_display_links = ["id", "description"]

    # filter sidebar on the right
    list_filter    = ["category", "date"]

    # search bar at the top
    search_fields  = ["description", "category"]

    # default sort order
    ordering       = ["-date"]

    # how many records per page
    list_per_page  = 20

    # fields that cannot be edited
    readonly_fields = ["date", "created_at", "updated_at"]

    # layout of the detail/edit page
    fieldsets = [
        ("Expense Info", {
            "fields": ["description", "amount", "category"]
        }),
        ("Timestamps", {
            "fields": ["date", "created_at", "updated_at"],
            "classes": ["collapse"],   # collapsible section
        }),
    ]


# ── Budget Admin ──────────────────────────────────────────────

@admin.register(Budget)
class BudgetAdmin(admin.ModelAdmin):

    # columns shown in the list view
    list_display   = ["id", "year", "month", "amount"]

    # clickable link column
    list_display_links = ["id"]

    # filter sidebar
    list_filter    = ["year", "month"]

    # default sort order
    ordering       = ["-year", "-month"]

    # how many records per page
    list_per_page  = 20