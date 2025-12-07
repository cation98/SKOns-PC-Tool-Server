"""
policies URL 설정
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import SoftwareCategoryViewSet, AllowedSoftwareViewSet, ClientSettingsView

router = DefaultRouter()
router.register('categories', SoftwareCategoryViewSet, basename='category')
router.register('software', AllowedSoftwareViewSet, basename='software')

urlpatterns = [
    path('', include(router.urls)),
    path('settings/', ClientSettingsView.as_view(), name='client-settings'),
]
