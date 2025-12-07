from django.contrib import admin
from .models import Announcement, News


@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'is_important', 'is_active', 'valid_from', 'created_at']
    list_filter = ['is_important', 'is_active', 'created_at']
    search_fields = ['title', 'content']
    readonly_fields = ['view_count', 'created_at', 'updated_at']


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'author', 'is_active', 'view_count', 'created_at']
    list_filter = ['category', 'is_active', 'created_at']
    search_fields = ['title', 'content']
    readonly_fields = ['view_count', 'created_at', 'updated_at']
