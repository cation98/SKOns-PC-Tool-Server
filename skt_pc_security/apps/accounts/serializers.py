"""
사용자 및 PC 시리얼라이저
"""
from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import get_user_model
from .models import PC

User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    """사용자 정보 시리얼라이저"""

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'department', 'employee_id', 'role']
        read_only_fields = ['id', 'role']


class PCSerializer(serializers.ModelSerializer):
    """PC 정보 시리얼라이저"""
    user = UserSerializer(read_only=True)

    class Meta:
        model = PC
        fields = ['id', 'hostname', 'mac_address', 'user', 'department',
                  'domain', 'os_version', 'first_seen', 'last_seen', 'is_active']
        read_only_fields = ['id', 'first_seen', 'last_seen']


class PCRegisterSerializer(serializers.Serializer):
    """PC 등록 요청 시리얼라이저"""
    hostname = serializers.CharField(max_length=50)
    mac_address = serializers.CharField(max_length=17, required=False, allow_blank=True)
    os_version = serializers.CharField(max_length=100, required=False, allow_blank=True)
    username = serializers.CharField(max_length=150, required=False, allow_blank=True)
    domain = serializers.CharField(max_length=100, required=False, allow_blank=True)

    def create(self, validated_data):
        hostname = validated_data['hostname']
        mac_address = validated_data.get('mac_address', '')
        os_version = validated_data.get('os_version', '')
        domain = validated_data.get('domain', '')

        # hostname에서 employee_id 추출 (SKT 규칙: 4-10번째 문자)
        # 예: SKTTEST1234567 -> TEST123
        username = validated_data.get('username', '')
        if not username and len(hostname) >= 10:
            username = hostname[3:10]
        if not username:
            username = hostname

        # 사용자 조회 또는 생성
        user, _ = User.objects.get_or_create(
            username=username,
            defaults={'employee_id': username}
        )

        # PC 조회 또는 생성
        pc, created = PC.objects.update_or_create(
            hostname=hostname,
            defaults={
                'mac_address': mac_address,
                'os_version': os_version,
                'user': user,
                'department': user.department,
                'domain': domain,
            }
        )

        return pc, user


class PCRegisterResponseSerializer(serializers.Serializer):
    """PC 등록 응답 시리얼라이저"""
    id = serializers.IntegerField()
    hostname = serializers.CharField()
    user = UserSerializer()
    access_token = serializers.CharField()
    refresh_token = serializers.CharField()
