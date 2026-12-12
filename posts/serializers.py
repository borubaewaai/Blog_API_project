from rest_framework import serializers

from .models import Post


class PostSerializer(serializers.ModelSerializer):
    author = serializers.EmailField(source="author.email", read_only=True)

    class Meta:
        model = Post
        fields = ("id", "title", "content", "author", "created_at", "updated_at")
        read_only_fields = ("id", "created_at", "updated_at")