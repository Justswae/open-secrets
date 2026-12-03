from django.urls import path 
from . import views 

urlpatterns = [
    path('create-post/', views.create_post, name='create_post'),
    path('posts/<int:post_id>/', views.post_detail, name= 'post_detail'),
    path('posts/<int:post_id>/edit/', views.edit_post, name='edit_post'),
    path('posts/<int:post_id>/delete/', views.delete_post, name='delete_post'),
    path('posts/<int:post_id>/comment/', views.add_comment, name='add_comment'),
    path('comments/<int:comment_id>/delete/', views.delete_comment, name='delete_comment'),
    path('<int:post_id>/like/', views.toggle_like, name='toggle_like'),
]