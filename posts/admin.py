from django.contrib import admin
from . models import Post, Comment

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):

    list_display = [
        'id',
        'author',
        'created_at',
        'updated_at'
    ]

    list_filter =[
        'created_at'
    ]

    search_fields = [
        'author__username',
        'content'
    ]

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):

    list_display = [
        'id',
        'author',
        'post',
        'created_at'
    ]

    list_filter = [
        'created_at'
    ]

    search_fields = [
        'author__username',
        'content'
    ]