"""
보안 점검 시리얼라이저
"""
from rest_framework import serializers
from apps.accounts.serializers import PCSerializer
from .models import CheckHistory, CheckItem


class CheckItemSerializer(serializers.ModelSerializer):
    """점검 항목 시리얼라이저"""

    class Meta:
        model = CheckItem
        fields = ['id', 'category', 'name', 'status', 'current_state', 'details']
        read_only_fields = ['id']


class CheckHistorySerializer(serializers.ModelSerializer):
    """점검 이력 시리얼라이저 (목록용)"""
    pc_hostname = serializers.CharField(source='pc.hostname', read_only=True)

    class Meta:
        model = CheckHistory
        fields = ['id', 'pc_hostname', 'completion_time', 'total_score',
                  'summary', 'interview_completed', 'interview_score', 'created_at']
        read_only_fields = ['id', 'created_at']


class CheckHistoryDetailSerializer(serializers.ModelSerializer):
    """점검 이력 상세 시리얼라이저"""
    pc = PCSerializer(read_only=True)
    items = CheckItemSerializer(many=True, read_only=True)

    class Meta:
        model = CheckHistory
        fields = ['id', 'pc', 'completion_time', 'total_score', 'summary',
                  'interview_completed', 'interview_score', 'items', 'created_at']
        read_only_fields = ['id', 'created_at']


class CheckSubmitSerializer(serializers.Serializer):
    """점검결과 제출 시리얼라이저"""
    completion_time = serializers.DateTimeField()
    total_score = serializers.FloatField()
    summary = serializers.DictField()
    items = CheckItemSerializer(many=True)
    interview_completed = serializers.BooleanField(default=False)
    interview_score = serializers.FloatField(required=False, allow_null=True)

    def create(self, validated_data):
        items_data = validated_data.pop('items')
        pc = self.context['pc']
        user = self.context['user']

        history = CheckHistory.objects.create(
            pc=pc,
            submitted_by=user,
            **validated_data
        )

        for item_data in items_data:
            CheckItem.objects.create(history=history, **item_data)

        return history


class StatisticsSerializer(serializers.Serializer):
    """통계 시리얼라이저"""
    total_pcs = serializers.IntegerField()
    checked_pcs = serializers.IntegerField()
    average_score = serializers.FloatField()
    pass_rate = serializers.FloatField()
    recent_checks = CheckHistorySerializer(many=True)
