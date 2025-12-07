"""
공지사항/뉴스 뷰
"""
from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db import models
from django.utils import timezone

from common.permissions import IsAdminUser
from .models import Announcement, News
from .serializers import (
    AnnouncementListSerializer, AnnouncementDetailSerializer, AnnouncementCreateSerializer,
    NewsListSerializer, NewsDetailSerializer, NewsCreateSerializer
)


class AnnouncementViewSet(viewsets.ModelViewSet):
    """공지사항 ViewSet"""
    permission_classes = [IsAuthenticated]
    filterset_fields = ['is_important', 'is_active']
    search_fields = ['title', 'content']
    ordering_fields = ['created_at', 'is_important']

    def get_queryset(self):
        queryset = Announcement.objects.select_related('author')

        # 일반 사용자는 활성화된 공지만 조회
        if self.request.user.role != 'admin':
            now = timezone.now()
            queryset = queryset.filter(
                is_active=True,
                valid_from__lte=now
            ).filter(
                models.Q(valid_until__isnull=True) | models.Q(valid_until__gte=now)
            )

        return queryset

    def get_serializer_class(self):
        if self.action == 'list':
            return AnnouncementListSerializer
        if self.action in ['create', 'update', 'partial_update']:
            return AnnouncementCreateSerializer
        return AnnouncementDetailSerializer

    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsAuthenticated(), IsAdminUser()]
        return super().get_permissions()

    def retrieve(self, request, *args, **kwargs):
        """공지사항 상세 조회 (조회수 증가)"""
        instance = self.get_object()
        instance.view_count += 1
        instance.save(update_fields=['view_count'])
        serializer = self.get_serializer(instance)
        return Response(serializer.data)


class NewsViewSet(viewsets.ModelViewSet):
    """뉴스 ViewSet"""
    permission_classes = [IsAuthenticated]
    filterset_fields = ['category', 'is_active']
    search_fields = ['title', 'content']
    ordering_fields = ['created_at', 'view_count']

    def get_queryset(self):
        queryset = News.objects.select_related('author')

        # 일반 사용자는 활성화된 뉴스만 조회
        if self.request.user.role != 'admin':
            queryset = queryset.filter(is_active=True)

        return queryset

    def get_serializer_class(self):
        if self.action == 'list':
            return NewsListSerializer
        if self.action in ['create', 'update', 'partial_update']:
            return NewsCreateSerializer
        return NewsDetailSerializer

    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsAuthenticated(), IsAdminUser()]
        return super().get_permissions()

    def retrieve(self, request, *args, **kwargs):
        """뉴스 상세 조회 (조회수 증가)"""
        instance = self.get_object()
        instance.view_count += 1
        instance.save(update_fields=['view_count'])
        serializer = self.get_serializer(instance)
        return Response(serializer.data)
