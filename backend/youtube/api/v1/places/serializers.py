from rest_framework import serializers
from django.contrib.auth.models import User
from djangoapp.models import Video, Comment


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username']


class CommentSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = Comment
        fields = ['id', 'user', 'content', 'created_at']


class VideoSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    comments = CommentSerializer(many=True, read_only=True)

    class Meta:
        model = Video
        fields = [
            'id',
            'user',
            'title',
            'description',
            'video_file',
            'thumbnail',
            'duration',
            'views',
            'likes',
            'uploaded_at',
            'is_public',
            'comments',
        ]
