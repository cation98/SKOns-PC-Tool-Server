"""
공지사항/뉴스 시리얼라이저
"""
from rest_framework import serializers
from apps.accounts.serializers import UserSerializer
from .models import Announcement, News


class AnnouncementListSerializer(serializers.ModelSerializer):
    """공지사항 목록 시리얼라이저"""
    author_name = serializers.CharField(source='author.username', read_only=True)

    class Meta:
        model = Announcement
        fields = ['id', 'title', 'author_name', 'is_important',
                  'view_count', 'created_at']
        read_only_fields = ['id', 'view_count', 'created_at']


class AnnouncementDetailSerializer(serializers.ModelSerializer):
    """공지사항 상세 시리얼라이저"""
    author = UserSerializer(read_only=True)

    class Meta:
        model = Announcement
        fields = ['id', 'title', 'content', 'author', 'is_important',
                  'valid_from', 'valid_until', 'view_count', 'created_at', 'updated_at']
        read_only_fields = ['id', 'view_count', 'created_at', 'updated_at']


class AnnouncementCreateSerializer(serializers.ModelSerializer):
    """공지사항 생성 시리얼라이저"""

    class Meta:
        model = Announcement
        fields = ['title', 'content', 'is_important', 'valid_from', 'valid_until']

    def create(self, validated_data):
        validated_data['author'] = self.context['request'].user
        return super().create(validated_data)


class NewsListSerializer(serializers.ModelSerializer):
    """뉴스 목록 시리얼라이저"""
    author_name = serializers.CharField(source='author.username', read_only=True)
    category_display = serializers.CharField(source='get_category_display', read_only=True)

    class Meta:
        model = News
        fields = ['id', 'title', 'category', 'category_display', 'author_name',
                  'thumbnail', 'view_count', 'created_at']
        read_only_fields = ['id', 'view_count', 'created_at']


class NewsDetailSerializer(serializers.ModelSerializer):
    """뉴스 상세 시리얼라이저"""
    author = UserSerializer(read_only=True)
    category_display = serializers.CharField(source='get_category_display', read_only=True)

    class Meta:
        model = News
        fields = ['id', 'title', 'content', 'category', 'category_display',
                  'author', 'thumbnail', 'view_count', 'created_at', 'updated_at']
        read_only_fields = ['id', 'view_count', 'created_at', 'updated_at']


class NewsCreateSerializer(serializers.ModelSerializer):
    """뉴스 생성 시리얼라이저"""

    class Meta:
        model = News
        fields = ['title', 'content', 'category', 'thumbnail']

    def create(self, validated_data):
        validated_data['author'] = self.context['request'].user
        return super().create(validated_data)
