
from django.db import models
from django.contrib.auth.models import User


class Category(models.Model):
   
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        verbose_name_plural = 'Categories'

    def __str__(self):
        return self.name


class Channel(models.Model):
   
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='channel')
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    profile_image = models.ImageField(upload_to='channel_profiles/', blank=True, null=True)
    banner_image = models.ImageField(upload_to='channel_banners/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    subscribers = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.name


class Video(models.Model):
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='videos')
    channel = models.ForeignKey(Channel, on_delete=models.CASCADE, related_name='videos')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, related_name='videos')
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    video_file = models.FileField(upload_to='videos/')
    thumbnail = models.ImageField(upload_to='thumbnails/', blank=True, null=True)
    duration = models.PositiveIntegerField(help_text="Duration in seconds", null=True, blank=True)
    views = models.PositiveIntegerField(default=0)
    likes = models.PositiveIntegerField(default=0)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    is_public = models.BooleanField(default=True)

    class Meta:
        ordering = ['-uploaded_at']

    def __str__(self):
        return f"{self.title} by {self.user.username}"



class Comment(models.Model):
    video = models.ForeignKey(Video, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments')
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']

    def _str_(self):
        return f"Comment by {self.user.username} on {self.video.title}"