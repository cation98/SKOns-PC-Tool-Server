from django.contrib import admin
from .models import Post, Reply, Attachment


class ReplyInline(admin.TabularInline):
    model = Reply
    extra = 0
    readonly_fields = ['author', 'content', 'created_at']


class AttachmentInline(admin.TabularInline):
    model = Attachment
    extra = 0


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'view_count', 'created_at']
    list_filter = ['created_at', 'author__department']
    search_fields = ['title', 'content', 'author__username']
    readonly_fields = ['view_count', 'created_at', 'updated_at']
    inlines = [ReplyInline, AttachmentInline]


@admin.register(Reply)
class ReplyAdmin(admin.ModelAdmin):
    list_display = ['post', 'author', 'created_at']
    list_filter = ['created_at']
    search_fields = ['content', 'author__username']
