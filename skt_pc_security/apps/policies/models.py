"""
S/W 정책 모델
"""
from django.db import models


class SoftwareCategory(models.Model):
    """소프트웨어 카테고리"""

    name = models.CharField(max_length=50, unique=True, verbose_name='카테고리명')
    description = models.TextField(blank=True, verbose_name='설명')
    order = models.PositiveIntegerField(default=0, verbose_name='정렬 순서')

    class Meta:
        db_table = 'policies_softwarecategory'
        ordering = ['order', 'name']
        verbose_name = '소프트웨어 카테고리'
        verbose_name_plural = '소프트웨어 카테고리 목록'

    def __str__(self):
        return self.name


class AllowedSoftware(models.Model):
    """화이트리스트 소프트웨어"""

    name = models.CharField(max_length=200, verbose_name='소프트웨어명')
    publisher = models.CharField(max_length=200, blank=True, verbose_name='게시자')
    category = models.ForeignKey(
        SoftwareCategory,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='software_list',
        verbose_name='카테고리'
    )
    version_regex = models.CharField(max_length=100, blank=True, verbose_name='버전 정규식')
    is_mandatory = models.BooleanField(default=False, verbose_name='필수 설치')
    check_path = models.CharField(max_length=500, blank=True, verbose_name='확인 경로')
    check_registry = models.CharField(max_length=500, blank=True, verbose_name='확인 레지스트리')
    check_service = models.CharField(max_length=100, blank=True, verbose_name='확인 서비스명')
    description = models.TextField(blank=True, verbose_name='설명')
    install_guide = models.TextField(blank=True, verbose_name='설치 안내')
    is_active = models.BooleanField(default=True, verbose_name='활성')

    created_at = models.DateTimeField(auto_now_add=True, verbose_name='등록일')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='수정일')

    class Meta:
        db_table = 'policies_allowedsoftware'
        ordering = ['-is_mandatory', 'category', 'name']
        verbose_name = '화이트리스트 소프트웨어'
        verbose_name_plural = '화이트리스트 소프트웨어 목록'
        unique_together = ['name', 'publisher']

    def __str__(self):
        mandatory = '[필수] ' if self.is_mandatory else ''
        return f"{mandatory}{self.name} ({self.publisher})" if self.publisher else f"{mandatory}{self.name}"


class ClientSettings(models.Model):
    """클라이언트 설정"""

    key = models.CharField(max_length=100, unique=True, verbose_name='설정 키')
    value = models.TextField(verbose_name='설정 값')
    description = models.TextField(blank=True, verbose_name='설명')
    is_active = models.BooleanField(default=True, verbose_name='활성')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='수정일')

    class Meta:
        db_table = 'policies_clientsettings'
        ordering = ['key']
        verbose_name = '클라이언트 설정'
        verbose_name_plural = '클라이언트 설정 목록'

    def __str__(self):
        return self.key
