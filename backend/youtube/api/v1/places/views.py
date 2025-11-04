from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from django.shortcuts import get_object_or_404
from djangoapp.models import Video, Comment  # 👈 adjust if models are in another app
from .serializers import VideoSerializer, CommentSerializer


# ----------------------------------
# LIST ALL VIDEOS / CREATE A NEW ONE
# ----------------------------------
@api_view(["GET", "POST"])
@permission_classes([IsAuthenticatedOrReadOnly])
def video_list(request):
    if request.method == "GET":
        videos = Video.objects.all().order_by("-uploaded_at")
        serializer = VideoSerializer(videos, many=True)
        return Response(serializer.data)

    elif request.method == "POST":
        serializer = VideoSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ------------------------------
# GET / UPDATE / DELETE A VIDEO
# ------------------------------
@api_view(["GET", "PUT", "DELETE"])
@permission_classes([IsAuthenticatedOrReadOnly])
def video_detail(request, pk):
    video = get_object_or_404(Video, pk=pk)

    if request.method == "GET":
        serializer = VideoSerializer(video)
        return Response(serializer.data)

    elif request.method == "PUT":
        if video.user != request.user:
            return Response({"error": "You are not allowed to edit this video."}, status=status.HTTP_403_FORBIDDEN)
        serializer = VideoSerializer(video, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == "DELETE":
        if video.user != request.user:
            return Response({"error": "You are not allowed to delete this video."}, status=status.HTTP_403_FORBIDDEN)
        video.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# --------------------
# LIST COMMENTS BY VIDEO
# --------------------
@api_view(["GET"])
def comment_list(request, video_id):
    video = get_object_or_404(Video, pk=video_id)
    comments = video.comments.all().order_by("-created_at")
    serializer = CommentSerializer(comments, many=True)
    return Response(serializer.data)


# --------------------
# ADD A COMMENT TO A VIDEO
# --------------------
@api_view(["POST"])
@permission_classes([IsAuthenticatedOrReadOnly])
def add_comment(request, video_id):
    video = get_object_or_404(Video, pk=video_id)
    serializer = CommentSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save(user=request.user, video=video)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
