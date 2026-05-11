from django.contrib import admin

from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ("title", "is_completed")
    list_editable = ("is_completed",)
    list_filter = ("is_completed",)
    search_fields = ("title", "description")
    ordering = ("title",)
    fieldsets = (
        (None, {
            "fields": ("title", "description", "is_completed"),
        }),
    )

    actions = ["mark_as_completed", "mark_as_incomplete"]

    @admin.action(description="Mark selected tasks as completed")
    def mark_as_completed(self, request, queryset):
        queryset.update(is_completed=True)

    @admin.action(description="Mark selected tasks as incomplete")
    def mark_as_incomplete(self, request, queryset):
        queryset.update(is_completed=False)
