from django.contrib import admin
from .models import CheckHistory, CheckItem


class CheckItemInline(admin.TabularInline):
    model = CheckItem
    extra = 0
    readonly_fields = ['category', 'name', 'status', 'current_state', 'details']
    can_delete = False


@admin.register(CheckHistory)
class CheckHistoryAdmin(admin.ModelAdmin):
    list_display = ['pc', 'completion_time', 'total_score', 'interview_completed', 'created_at']
    list_filter = ['interview_completed', 'completion_time', 'pc__department']
    search_fields = ['pc__hostname', 'pc__user__username']
    readonly_fields = ['created_at']
    inlines = [CheckItemInline]
    raw_id_fields = ['pc', 'submitted_by']
