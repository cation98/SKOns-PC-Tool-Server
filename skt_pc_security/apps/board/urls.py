"""
board URL 설정
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PostViewSet, ReplyDestroyView

router = DefaultRouter()
router.register('posts', PostViewSet, basename='post')

urlpatterns = [
    path('', include(router.urls)),
    path('replies/<int:pk>/', ReplyDestroyView.as_view(), name='reply-delete'),
]
