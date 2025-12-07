"""
accounts URL 설정
"""
from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import PCRegisterView, CurrentUserView, CurrentPCView

urlpatterns = [
    path('register-pc/', PCRegisterView.as_view(), name='register-pc'),
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('me/', CurrentUserView.as_view(), name='current-user'),
    path('me/pc/', CurrentPCView.as_view(), name='current-pc'),
]
