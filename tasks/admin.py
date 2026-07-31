from django.contrib import admin
from .models import Task, TaskComment

# Register your models here.
@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = [
        'id',
        'name',
        'description',
        'attachment',
        'user',
        'project',
        'status',
        'priority',
        'created_at',
        'updated_at',
        'due_date',
    ]
    list_filter = ['user', 'status', 'priority', 'project']
    search_fields = ['user', 'project']

@admin.register(TaskComment)
class TaskCommentAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "task",
        "user",
        "short_comment",
        "is_deleted",
        "created_at",
        "updated_at",
    )

    list_filter = ("deleted_at", "created_at")
    search_fields = ("comment", "user__username", "task__name")
    readonly_fields = ("created_at", "updated_at", "deleted_at")

    def short_comment(self, obj):
        return obj.comment[:40]
    short_comment.short_description = "Comment"