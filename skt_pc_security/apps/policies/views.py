"""
S/W 정책 뷰
"""
import re
from rest_framework import viewsets, status, generics
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from common.permissions import IsAdminUser
from .models import SoftwareCategory, AllowedSoftware, ClientSettings
from .serializers import (
    SoftwareCategorySerializer,
    AllowedSoftwareListSerializer, AllowedSoftwareDetailSerializer,
    AllowedSoftwareCreateSerializer,
    SoftwareCheckRequestSerializer, SoftwareCheckResponseSerializer,
    ClientSettingsSerializer
)


class SoftwareCategoryViewSet(viewsets.ModelViewSet):
    """소프트웨어 카테고리 ViewSet"""
    queryset = SoftwareCategory.objects.all()
    serializer_class = SoftwareCategorySerializer
    permission_classes = [IsAuthenticated]

    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsAuthenticated(), IsAdminUser()]
        return super().get_permissions()


class AllowedSoftwareViewSet(viewsets.ModelViewSet):
    """화이트리스트 소프트웨어 ViewSet"""
    permission_classes = [IsAuthenticated]
    filterset_fields = ['category', 'is_mandatory', 'is_active']
    search_fields = ['name', 'publisher', 'description']
    ordering_fields = ['name', 'is_mandatory', 'created_at']

    def get_queryset(self):
        queryset = AllowedSoftware.objects.select_related('category')

        # 일반 사용자는 활성화된 소프트웨어만 조회
        if self.request.user.role != 'admin':
            queryset = queryset.filter(is_active=True)

        return queryset

    def get_serializer_class(self):
        if self.action == 'list':
            return AllowedSoftwareListSerializer
        if self.action in ['create', 'update', 'partial_update']:
            return AllowedSoftwareCreateSerializer
        return AllowedSoftwareDetailSerializer

    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsAuthenticated(), IsAdminUser()]
        return super().get_permissions()

    @action(detail=False, methods=['get'])
    def mandatory(self, request):
        """필수 설치 소프트웨어 목록"""
        queryset = self.get_queryset().filter(is_mandatory=True)
        serializer = AllowedSoftwareListSerializer(queryset, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['post'])
    def check(self, request):
        """소프트웨어 설치 상태 확인"""
        serializer = SoftwareCheckRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        installed_software = serializer.validated_data['installed_software']
        mandatory_software = self.get_queryset().filter(is_mandatory=True)

        result = []
        for sw in mandatory_software:
            is_installed = False
            installed_version = None

            for installed in installed_software:
                name = installed.get('name', '')
                version = installed.get('version', '')

                # 이름 비교 (대소문자 무시)
                if sw.name.lower() in name.lower() or name.lower() in sw.name.lower():
                    is_installed = True
                    installed_version = version

                    # 버전 정규식 확인
                    if sw.version_regex:
                        if not re.match(sw.version_regex, version):
                            is_installed = False
                    break

            result.append({
                'software_id': sw.id,
                'name': sw.name,
                'is_mandatory': sw.is_mandatory,
                'is_installed': is_installed,
                'installed_version': installed_version,
            })

        return Response(result)


class ClientSettingsView(generics.ListAPIView):
    """클라이언트 설정 조회"""
    queryset = ClientSettings.objects.filter(is_active=True)
    serializer_class = ClientSettingsSerializer
    permission_classes = [IsAuthenticated]
    pagination_class = None  # 페이징 비활성화
