"""
사용자 및 PC 뷰
"""
from rest_framework import status, generics
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import get_user_model

from .models import PC
from .serializers import (
    UserSerializer, PCSerializer, PCRegisterSerializer,
    PCRegisterResponseSerializer
)

User = get_user_model()


class PCRegisterView(APIView):
    """PC 등록 및 토큰 발급"""
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = PCRegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        pc, user = serializer.save()

        # JWT 토큰 발급
        refresh = RefreshToken.for_user(user)
        refresh['pc_id'] = pc.id
        refresh['hostname'] = pc.hostname

        response_data = {
            'id': pc.id,
            'hostname': pc.hostname,
            'user': UserSerializer(user).data,
            'access_token': str(refresh.access_token),
            'refresh_token': str(refresh),
        }

        return Response(response_data, status=status.HTTP_201_CREATED)


class CurrentUserView(generics.RetrieveAPIView):
    """현재 로그인한 사용자 정보"""
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user


class CurrentPCView(generics.RetrieveAPIView):
    """현재 PC 정보"""
    serializer_class = PCSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        # JWT 토큰에서 pc_id 추출
        pc_id = self.request.auth.get('pc_id') if self.request.auth else None
        if pc_id:
            return PC.objects.filter(id=pc_id).first()
        # 사용자의 첫 번째 PC 반환
        return PC.objects.filter(user=self.request.user).first()
