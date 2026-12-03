from django.db import models
from django.conf import settings 

class Post(models.Model):

    author = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete = models.CASCADE, related_name= 'posts'
    )
    content = models.TextField(max_length=2000)
    image = models.ImageField(
        upload_to='post_images/',
        blank= True,
        null= True 
    )
    created_at = models.DateTimeField(
        auto_now_add=True
    )
    updated_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Post by {self.author.username}"
    

class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete= models.CASCADE, related_name="comments")
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="comments")
    content = models.TextField(max_length=1000)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True) 
    
    class Meta:
        ordering  = ['created_at']

    def __str__(self):
        return f"Comment by {self.author.username} on Post {self.post.id}"
    
class Like(models.Model):

    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name='likes'
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='likes'
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['post', 'user'],
                name='unique_post_like'
            )
        ]

    def __str__(self):
        return f"{self.user.username} liked Post {self.post.id}"