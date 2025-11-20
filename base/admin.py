from django.contrib import admin

from .models import HealthyProfile, MealLog


@admin.register(HealthyProfile)
class HealthyProfileAdmin(admin.ModelAdmin):
    list_display = (
        'user',
        'current_streak',
        'best_streak',
        'meals_logged',
        'last_logged_at',
    )
    search_fields = ('user__username', 'user__email')


@admin.register(MealLog)
class MealLogAdmin(admin.ModelAdmin):
    list_display = ('user', 'is_healthy', 'description', 'created_at')
    list_filter = ('is_healthy', 'created_at')
    search_fields = ('user__username', 'description')
