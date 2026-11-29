from django.contrib import admin

from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'priority', 'due_date', 'is_completed', 'created_at')
    list_filter = ('is_completed', 'priority', 'due_date')
    list_editable = ('is_completed',)
    search_fields = ('title', 'description', 'user__username')
    list_select_related = ('user',)
    date_hierarchy = 'created_at'
