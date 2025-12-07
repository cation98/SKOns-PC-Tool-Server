from django.contrib import admin
from .models import SoftwareCategory, AllowedSoftware, ClientSettings


@admin.register(SoftwareCategory)
class SoftwareCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'order']
    search_fields = ['name']


@admin.register(AllowedSoftware)
class AllowedSoftwareAdmin(admin.ModelAdmin):
    list_display = ['name', 'publisher', 'category', 'is_mandatory', 'is_active', 'created_at']
    list_filter = ['category', 'is_mandatory', 'is_active']
    search_fields = ['name', 'publisher', 'description']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(ClientSettings)
class ClientSettingsAdmin(admin.ModelAdmin):
    list_display = ['key', 'value', 'is_active', 'updated_at']
    list_filter = ['is_active']
    search_fields = ['key', 'description']
