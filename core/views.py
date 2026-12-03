from django.shortcuts import render
from django.db.models import Count, Exists, OuterRef, Value, BooleanField
from django.core.paginator import Paginator

from posts.models import Post, Like


def home(request):

    posts = Post.objects.select_related('author').annotate(
        comment_count=Count('comments', distinct=True),
        like_count=Count('likes', distinct=True),
    ).order_by('-created_at')

    if request.user.is_authenticated:

        user_likes = Like.objects.filter(
            post=OuterRef('pk'),
            user=request.user
        )

        posts = posts.annotate(
            has_liked=Exists(user_likes)
        )

    else:

        posts = posts.annotate(
            has_liked=Value(False, output_field=BooleanField())
        )

    paginator = Paginator(posts, 10)

    page_number = request.GET.get('page')

    page_obj = paginator.get_page(page_number)

    context = {
        'posts': page_obj,
        'page_obj': page_obj,
    }

    return render(request, 'core/home.html', context)