"""
Custom permission classes.
"""
from rest_framework import permissions


class IsAdminUser(permissions.BasePermission):
    """관리자 권한 확인"""

    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.role == 'admin'


class IsOwnerOrAdmin(permissions.BasePermission):
    """소유자 또는 관리자 권한 확인"""

    def has_object_permission(self, request, view, obj):
        if request.user.role == 'admin':
            return True
        # 객체에 author 또는 user 속성이 있는 경우 확인
        if hasattr(obj, 'author'):
            return obj.author == request.user
        if hasattr(obj, 'user'):
            return obj.user == request.user
        return False


class IsOwnerOrReadOnly(permissions.BasePermission):
    """소유자만 수정 가능, 읽기는 모두 허용"""

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        if hasattr(obj, 'author'):
            return obj.author == request.user
        if hasattr(obj, 'user'):
            return obj.user == request.user
        return False
