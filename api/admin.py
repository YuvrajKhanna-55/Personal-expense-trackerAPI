from django.contrib import admin

from .models import Category, SavingsGoal, Transaction


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["name", "type", "user"]
    list_filter = ["type"]


@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ["title", "amount", "type", "date", "user", "category"]
    list_filter = ["type", "date"]
    search_fields = ["title", "description"]


@admin.register(SavingsGoal)
class SavingsGoalAdmin(admin.ModelAdmin):
    list_display = ["name", "target_amount", "saved_amount", "deadline", "user"]