from django.urls import path
from . import views

urlpatterns = [
    path("videos/", views.video_list, name="video_list"),
    path("videos/<int:pk>/", views.video_detail, name="video_detail"),
    path("videos/<int:video_id>/comments/", views.comment_list, name="comment_list"),
    path("videos/<int:video_id>/comments/add/", views.add_comment, name="add_comment"),
]
