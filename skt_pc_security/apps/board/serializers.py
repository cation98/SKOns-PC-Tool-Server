"""
게시판 시리얼라이저
"""
from rest_framework import serializers
from apps.accounts.serializers import UserSerializer
from .models import Post, Reply, Attachment


class AttachmentSerializer(serializers.ModelSerializer):
    """첨부파일 시리얼라이저"""

    class Meta:
        model = Attachment
        fields = ['id', 'file', 'file_name', 'file_size', 'uploaded_at']
        read_only_fields = ['id', 'uploaded_at']


class ReplySerializer(serializers.ModelSerializer):
    """댓글 시리얼라이저"""
    author = UserSerializer(read_only=True)
    author_name = serializers.CharField(source='author.username', read_only=True)

    class Meta:
        model = Reply
        fields = ['id', 'author', 'author_name', 'content', 'created_at']
        read_only_fields = ['id', 'author', 'created_at']


class PostListSerializer(serializers.ModelSerializer):
    """게시글 목록 시리얼라이저"""
    author_name = serializers.CharField(source='author.username', read_only=True)
    author_department = serializers.CharField(source='author.department', read_only=True)
    reply_count = serializers.IntegerField(read_only=True)
    has_attachment = serializers.SerializerMethodField()

    class Meta:
        model = Post
        fields = ['id', 'title', 'author_name', 'author_department',
                  'view_count', 'reply_count', 'has_attachment', 'created_at']
        read_only_fields = ['id', 'view_count', 'created_at']

    def get_has_attachment(self, obj):
        return obj.attachments.exists()


class PostDetailSerializer(serializers.ModelSerializer):
    """게시글 상세 시리얼라이저"""
    author = UserSerializer(read_only=True)
    replies = ReplySerializer(many=True, read_only=True)
    attachments = AttachmentSerializer(many=True, read_only=True)

    class Meta:
        model = Post
        fields = ['id', 'title', 'content', 'author', 'view_count',
                  'replies', 'attachments', 'created_at', 'updated_at']
        read_only_fields = ['id', 'author', 'view_count', 'created_at', 'updated_at']


class PostCreateSerializer(serializers.ModelSerializer):
    """게시글 작성 시리얼라이저"""

    class Meta:
        model = Post
        fields = ['title', 'content']

    def create(self, validated_data):
        validated_data['author'] = self.context['request'].user
        return super().create(validated_data)
