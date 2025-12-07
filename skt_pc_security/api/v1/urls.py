"""
API v1 URL 설정
"""
from django.urls import path, include

urlpatterns = [
    path('auth/', include('apps.accounts.urls')),
    path('security/', include('apps.security.urls')),
    path('board/', include('apps.board.urls')),
    path('content/', include('apps.content.urls')),
    path('policies/', include('apps.policies.urls')),
]
