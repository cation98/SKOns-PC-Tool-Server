"""
공지사항/뉴스 모델
"""
from django.db import models
from django.conf import settings
from django.utils import timezone


class Announcement(models.Model):
    """공지사항"""

    title = models.CharField(max_length=200, verbose_name='제목')
    content = models.TextField(verbose_name='내용')
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name='announcements',
        verbose_name='작성자'
    )
    is_important = models.BooleanField(default=False, verbose_name='중요 공지')
    is_active = models.BooleanField(default=True, verbose_name='활성')
    valid_from = models.DateTimeField(default=timezone.now, verbose_name='게시 시작')
    valid_until = models.DateTimeField(null=True, blank=True, verbose_name='게시 종료')
    view_count = models.PositiveIntegerField(default=0, verbose_name='조회수')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='작성일')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='수정일')

    class Meta:
        db_table = 'content_announcement'
        ordering = ['-is_important', '-created_at']
        verbose_name = '공지사항'
        verbose_name_plural = '공지사항 목록'

    def __str__(self):
        return f"{'[중요] ' if self.is_important else ''}{self.title}"

    @property
    def is_valid(self):
        now = timezone.now()
        if self.valid_until:
            return self.valid_from <= now <= self.valid_until
        return self.valid_from <= now


class News(models.Model):
    """뉴스"""

    CATEGORY_CHOICES = [
        ('security', '보안'),
        ('update', '업데이트'),
        ('event', '이벤트'),
        ('general', '일반'),
    ]

    title = models.CharField(max_length=200, verbose_name='제목')
    content = models.TextField(verbose_name='내용')
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='general', verbose_name='카테고리')
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name='news_articles',
        verbose_name='작성자'
    )
    thumbnail = models.ImageField(upload_to='news/thumbnails/', null=True, blank=True, verbose_name='썸네일')
    is_active = models.BooleanField(default=True, verbose_name='활성')
    view_count = models.PositiveIntegerField(default=0, verbose_name='조회수')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='작성일')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='수정일')

    class Meta:
        db_table = 'content_news'
        ordering = ['-created_at']
        verbose_name = '뉴스'
        verbose_name_plural = '뉴스 목록'

    def __str__(self):
        return f"[{self.get_category_display()}] {self.title}"
