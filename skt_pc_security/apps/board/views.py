"""
게시판 뷰
"""
from rest_framework import viewsets, status, generics
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Count

from common.permissions import IsOwnerOrAdmin, IsOwnerOrReadOnly
from .models import Post, Reply
from .serializers import (
    PostListSerializer, PostDetailSerializer, PostCreateSerializer,
    ReplySerializer
)


class PostViewSet(viewsets.ModelViewSet):
    """게시글 ViewSet"""
    permission_classes = [IsAuthenticated]
    filterset_fields = ['author']
    search_fields = ['title', 'content']
    ordering_fields = ['created_at', 'view_count']

    def get_queryset(self):
        return Post.objects.select_related('author').annotate(
            reply_count=Count('replies')
        ).prefetch_related('attachments')

    def get_serializer_class(self):
        if self.action == 'list':
            return PostListSerializer
        if self.action in ['create', 'update', 'partial_update']:
            return PostCreateSerializer
        return PostDetailSerializer

    def get_permissions(self):
        if self.action in ['update', 'partial_update', 'destroy']:
            return [IsAuthenticated(), IsOwnerOrAdmin()]
        return super().get_permissions()

    def retrieve(self, request, *args, **kwargs):
        """게시글 상세 조회 (조회수 증가)"""
        instance = self.get_object()
        instance.view_count += 1
        instance.save(update_fields=['view_count'])
        serializer = self.get_serializer(instance)
        return Response(serializer.data)

    @action(detail=True, methods=['get', 'post'])
    def replies(self, request, pk=None):
        """댓글 목록 조회 및 작성"""
        post = self.get_object()

        if request.method == 'GET':
            replies = post.replies.select_related('author')
            serializer = ReplySerializer(replies, many=True)
            return Response(serializer.data)

        # POST - 댓글 작성
        serializer = ReplySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(post=post, author=request.user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class ReplyDestroyView(generics.DestroyAPIView):
    """댓글 삭제"""
    queryset = Reply.objects.all()
    permission_classes = [IsAuthenticated, IsOwnerOrAdmin]
