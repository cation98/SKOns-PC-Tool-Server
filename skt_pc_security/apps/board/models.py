"""
게시판 모델
"""
from django.db import models
from django.conf import settings


class Post(models.Model):
    """게시글"""

    title = models.CharField(max_length=200, verbose_name='제목')
    content = models.TextField(verbose_name='내용')
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name='posts',
        verbose_name='작성자'
    )
    view_count = models.PositiveIntegerField(default=0, verbose_name='조회수')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='작성일')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='수정일')

    class Meta:
        db_table = 'board_post'
        ordering = ['-created_at']
        verbose_name = '게시글'
        verbose_name_plural = '게시글 목록'

    def __str__(self):
        return self.title

    @property
    def reply_count(self):
        return self.replies.count()


class Reply(models.Model):
    """댓글"""

    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name='replies',
        verbose_name='게시글'
    )
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name='replies',
        verbose_name='작성자'
    )
    content = models.TextField(verbose_name='내용')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='작성일')

    class Meta:
        db_table = 'board_reply'
        ordering = ['created_at']
        verbose_name = '댓글'
        verbose_name_plural = '댓글 목록'

    def __str__(self):
        return f"{self.post.title}의 댓글 - {self.author}"


class Attachment(models.Model):
    """첨부파일"""

    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name='attachments',
        verbose_name='게시글'
    )
    file = models.FileField(upload_to='attachments/%Y/%m/', verbose_name='파일')
    file_name = models.CharField(max_length=255, verbose_name='파일명')
    file_size = models.PositiveIntegerField(default=0, verbose_name='파일 크기')
    uploaded_at = models.DateTimeField(auto_now_add=True, verbose_name='업로드일')

    class Meta:
        db_table = 'board_attachment'
        verbose_name = '첨부파일'
        verbose_name_plural = '첨부파일 목록'

    def __str__(self):
        return self.file_name
