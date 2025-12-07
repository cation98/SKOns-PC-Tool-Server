"""
content URL 설정
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import AnnouncementViewSet, NewsViewSet

router = DefaultRouter()
router.register('announcements', AnnouncementViewSet, basename='announcement')
router.register('news', NewsViewSet, basename='news')

urlpatterns = [
    path('', include(router.urls)),
]
