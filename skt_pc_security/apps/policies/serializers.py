"""
S/W 정책 시리얼라이저
"""
from rest_framework import serializers
from .models import SoftwareCategory, AllowedSoftware, ClientSettings


class SoftwareCategorySerializer(serializers.ModelSerializer):
    """소프트웨어 카테고리 시리얼라이저"""

    class Meta:
        model = SoftwareCategory
        fields = ['id', 'name', 'description', 'order']


class AllowedSoftwareListSerializer(serializers.ModelSerializer):
    """화이트리스트 소프트웨어 목록 시리얼라이저"""
    category_name = serializers.CharField(source='category.name', read_only=True)

    class Meta:
        model = AllowedSoftware
        fields = ['id', 'name', 'publisher', 'category', 'category_name',
                  'is_mandatory', 'check_path', 'description']


class AllowedSoftwareDetailSerializer(serializers.ModelSerializer):
    """화이트리스트 소프트웨어 상세 시리얼라이저"""
    category = SoftwareCategorySerializer(read_only=True)

    class Meta:
        model = AllowedSoftware
        fields = ['id', 'name', 'publisher', 'category', 'version_regex',
                  'is_mandatory', 'check_path', 'check_registry', 'check_service',
                  'description', 'install_guide', 'is_active', 'created_at', 'updated_at']


class AllowedSoftwareCreateSerializer(serializers.ModelSerializer):
    """화이트리스트 소프트웨어 생성 시리얼라이저"""

    class Meta:
        model = AllowedSoftware
        fields = ['name', 'publisher', 'category', 'version_regex',
                  'is_mandatory', 'check_path', 'check_registry', 'check_service',
                  'description', 'install_guide', 'is_active']


class SoftwareCheckRequestSerializer(serializers.Serializer):
    """소프트웨어 설치 상태 확인 요청 시리얼라이저"""
    installed_software = serializers.ListField(
        child=serializers.DictField(),
        help_text='설치된 소프트웨어 목록'
    )


class SoftwareCheckResponseSerializer(serializers.Serializer):
    """소프트웨어 설치 상태 확인 응답 시리얼라이저"""
    software_id = serializers.IntegerField()
    name = serializers.CharField()
    is_mandatory = serializers.BooleanField()
    is_installed = serializers.BooleanField()
    installed_version = serializers.CharField(allow_null=True)


class ClientSettingsSerializer(serializers.ModelSerializer):
    """클라이언트 설정 시리얼라이저"""

    class Meta:
        model = ClientSettings
        fields = ['key', 'value', 'description']
