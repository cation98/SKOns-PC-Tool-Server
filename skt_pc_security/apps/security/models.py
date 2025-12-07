"""
보안 점검 모델
"""
from django.db import models
from django.conf import settings


class CheckHistory(models.Model):
    """점검 이력"""

    pc = models.ForeignKey(
        'accounts.PC',
        on_delete=models.CASCADE,
        related_name='check_histories',
        verbose_name='PC'
    )
    submitted_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='submitted_checks',
        verbose_name='제출자'
    )
    completion_time = models.DateTimeField(verbose_name='점검 완료 시간')
    total_score = models.FloatField(verbose_name='총점')
    summary = models.JSONField(default=dict, verbose_name='요약')
    # summary 예: {"pass": 18, "fail": 2, "error": 1, "na": 0}

    interview_completed = models.BooleanField(default=False, verbose_name='인터뷰 점검 완료')
    interview_score = models.FloatField(null=True, blank=True, verbose_name='인터뷰 점수')

    created_at = models.DateTimeField(auto_now_add=True, verbose_name='등록일')

    class Meta:
        db_table = 'security_checkhistory'
        ordering = ['-completion_time']
        verbose_name = '점검 이력'
        verbose_name_plural = '점검 이력 목록'
        indexes = [
            models.Index(fields=['pc', '-completion_time']),
        ]

    def __str__(self):
        return f"{self.pc.hostname} - {self.completion_time.strftime('%Y-%m-%d %H:%M')}"


class CheckItem(models.Model):
    """개별 점검 항목 결과"""

    STATUS_CHOICES = [
        ('pass', '양호'),
        ('fail', '미흡'),
        ('error', '오류'),
        ('na', '해당없음'),
    ]

    history = models.ForeignKey(
        CheckHistory,
        on_delete=models.CASCADE,
        related_name='items',
        verbose_name='점검 이력'
    )
    category = models.CharField(max_length=50, verbose_name='카테고리')
    name = models.CharField(max_length=100, verbose_name='항목명')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, verbose_name='상태')
    current_state = models.CharField(max_length=500, blank=True, verbose_name='현재 상태')
    details = models.TextField(blank=True, verbose_name='상세 내용')

    class Meta:
        db_table = 'security_checkitem'
        verbose_name = '점검 항목'
        verbose_name_plural = '점검 항목 목록'

    def __str__(self):
        return f"{self.category} - {self.name}: {self.status}"
