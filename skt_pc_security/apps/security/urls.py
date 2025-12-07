"""
security URL 설정
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CheckHistoryViewSet, StatisticsView, DepartmentStatisticsView

router = DefaultRouter()
router.register('checks', CheckHistoryViewSet, basename='check')

urlpatterns = [
    path('', include(router.urls)),
    path('statistics/', StatisticsView.as_view(), name='statistics'),
    path('statistics/department/', DepartmentStatisticsView.as_view(), name='department-statistics'),
]
