"""
보안 점검 뷰
"""
from rest_framework import viewsets, status, generics
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Avg, Count
from django.utils import timezone
from datetime import timedelta

from apps.accounts.models import PC
from common.permissions import IsAdminUser
from .models import CheckHistory, CheckItem
from .serializers import (
    CheckHistorySerializer, CheckHistoryDetailSerializer,
    CheckSubmitSerializer, StatisticsSerializer
)


class CheckHistoryViewSet(viewsets.ModelViewSet):
    """점검 이력 ViewSet"""
    serializer_class = CheckHistorySerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        queryset = CheckHistory.objects.select_related('pc')

        # 관리자가 아니면 자신의 PC 점검 이력만 조회
        if user.role != 'admin':
            queryset = queryset.filter(pc__user=user)

        # 필터링
        pc_id = self.request.query_params.get('pc_id')
        if pc_id:
            queryset = queryset.filter(pc_id=pc_id)

        hostname = self.request.query_params.get('hostname')
        if hostname:
            queryset = queryset.filter(pc__hostname__icontains=hostname)

        return queryset

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return CheckHistoryDetailSerializer
        if self.action == 'create':
            return CheckSubmitSerializer
        return CheckHistorySerializer

    def create(self, request, *args, **kwargs):
        """점검결과 제출"""
        # PC 정보 가져오기 (JWT 토큰 또는 사용자의 첫 번째 PC)
        pc_id = getattr(request.auth, 'get', lambda x: None)('pc_id')
        if pc_id:
            pc = PC.objects.filter(id=pc_id).first()
        else:
            pc = PC.objects.filter(user=request.user).first()

        if not pc:
            return Response(
                {'error': 'PC 정보를 찾을 수 없습니다. 먼저 PC를 등록해주세요.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = self.get_serializer(
            data=request.data,
            context={'pc': pc, 'user': request.user}
        )
        serializer.is_valid(raise_exception=True)
        history = serializer.save()

        # PC 마지막 접속 시간 업데이트
        pc.last_seen = timezone.now()
        pc.save(update_fields=['last_seen'])

        return Response(
            CheckHistorySerializer(history).data,
            status=status.HTTP_201_CREATED
        )

    @action(detail=False, methods=['get'])
    def latest(self, request):
        """최근 점검 결과"""
        pc_id = request.query_params.get('pc_id')
        queryset = self.get_queryset()

        if pc_id:
            queryset = queryset.filter(pc_id=pc_id)

        latest = queryset.first()
        if latest:
            serializer = CheckHistoryDetailSerializer(latest)
            return Response(serializer.data)
        return Response({'detail': '점검 이력이 없습니다.'}, status=status.HTTP_404_NOT_FOUND)


class StatisticsView(generics.GenericAPIView):
    """통계 조회"""
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        now = timezone.now()
        thirty_days_ago = now - timedelta(days=30)

        # 기본 통계
        if user.role == 'admin':
            total_pcs = PC.objects.filter(is_active=True).count()
            recent_checks = CheckHistory.objects.filter(
                completion_time__gte=thirty_days_ago
            )
        else:
            total_pcs = PC.objects.filter(user=user, is_active=True).count()
            recent_checks = CheckHistory.objects.filter(
                pc__user=user,
                completion_time__gte=thirty_days_ago
            )

        checked_pcs = recent_checks.values('pc').distinct().count()
        avg_score = recent_checks.aggregate(avg=Avg('total_score'))['avg'] or 0

        # 양호 비율 계산
        total_items = CheckItem.objects.filter(
            history__in=recent_checks
        ).count()
        pass_items = CheckItem.objects.filter(
            history__in=recent_checks,
            status='pass'
        ).count()
        pass_rate = (pass_items / total_items * 100) if total_items > 0 else 0

        data = {
            'total_pcs': total_pcs,
            'checked_pcs': checked_pcs,
            'average_score': round(avg_score, 1),
            'pass_rate': round(pass_rate, 1),
            'recent_checks': CheckHistorySerializer(
                recent_checks[:10], many=True
            ).data
        }

        return Response(data)


class DepartmentStatisticsView(generics.GenericAPIView):
    """부서별 통계 (관리자 전용)"""
    permission_classes = [IsAdminUser]

    def get(self, request):
        now = timezone.now()
        thirty_days_ago = now - timedelta(days=30)

        # 부서별 통계
        stats = PC.objects.filter(is_active=True).values('department').annotate(
            pc_count=Count('id'),
        )

        result = []
        for stat in stats:
            dept = stat['department'] or '미지정'
            dept_checks = CheckHistory.objects.filter(
                pc__department=stat['department'],
                completion_time__gte=thirty_days_ago
            )
            avg_score = dept_checks.aggregate(avg=Avg('total_score'))['avg'] or 0

            result.append({
                'department': dept,
                'pc_count': stat['pc_count'],
                'checked_count': dept_checks.values('pc').distinct().count(),
                'average_score': round(avg_score, 1),
            })

        return Response(result)
