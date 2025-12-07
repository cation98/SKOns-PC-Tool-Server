"""
사용자 및 PC 모델
"""
from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """SKT 사용자 모델"""

    ROLE_CHOICES = [
        ('user', '일반 사용자'),
        ('admin', '관리자'),
        ('auditor', '감사자'),
    ]

    department = models.CharField(max_length=100, blank=True, verbose_name='부서')
    employee_id = models.CharField(max_length=20, blank=True, verbose_name='사번')
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='user', verbose_name='역할')
    phone = models.CharField(max_length=20, blank=True, verbose_name='연락처')

    class Meta:
        db_table = 'accounts_user'
        verbose_name = '사용자'
        verbose_name_plural = '사용자 목록'

    def __str__(self):
        return f"{self.username} ({self.department})"


class PC(models.Model):
    """등록된 PC 정보"""

    hostname = models.CharField(max_length=50, unique=True, verbose_name='호스트명')
    mac_address = models.CharField(max_length=17, blank=True, verbose_name='MAC 주소')
    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='pcs',
        verbose_name='사용자'
    )
    department = models.CharField(max_length=100, blank=True, verbose_name='부서')
    domain = models.CharField(max_length=50, default='SKT.AD', verbose_name='도메인')
    os_version = models.CharField(max_length=100, blank=True, verbose_name='OS 버전')
    first_seen = models.DateTimeField(auto_now_add=True, verbose_name='최초 등록')
    last_seen = models.DateTimeField(auto_now=True, verbose_name='마지막 접속')
    is_active = models.BooleanField(default=True, verbose_name='활성 상태')

    class Meta:
        db_table = 'accounts_pc'
        ordering = ['-last_seen']
        verbose_name = 'PC'
        verbose_name_plural = 'PC 목록'

    def __str__(self):
        return f"{self.hostname} ({self.user.username if self.user else 'N/A'})"
