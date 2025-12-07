from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, PC


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ['username', 'email', 'department', 'role', 'is_active']
    list_filter = ['role', 'department', 'is_active']
    search_fields = ['username', 'email', 'department', 'employee_id']
    fieldsets = UserAdmin.fieldsets + (
        ('추가 정보', {'fields': ('department', 'employee_id', 'role', 'phone')}),
    )


@admin.register(PC)
class PCAdmin(admin.ModelAdmin):
    list_display = ['hostname', 'user', 'department', 'domain', 'last_seen', 'is_active']
    list_filter = ['domain', 'department', 'is_active']
    search_fields = ['hostname', 'mac_address', 'user__username']
    raw_id_fields = ['user']
