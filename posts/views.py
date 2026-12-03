from django.shortcuts import redirect, render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST

from . models import Post, Comment, Like
from . forms import PostForm, CommentForm

from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.shortcuts import get_object_or_404, redirect
from django.utils.http import url_has_allowed_host_and_scheme

from django.http import JsonResponse

@login_required 
def create_post(request):

    if request.method == 'POST':
        form = PostForm(
            request.POST, request.FILES
        )
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return redirect('home')
        
    else:
        form = PostForm()
    return render(request, 'posts/create_post.html', {'form':form})

def post_detail(request, post_id):
    post = get_object_or_404(
        Post.objects.select_related('author'),
        id=post_id
    )

    comments = post.comments.select_related('author').all()

    comment_form = CommentForm()

    like_count = post.likes.count()

    has_liked = False

    if request.user.is_authenticated:
        has_liked = Like.objects.filter(
            post=post,
            user=request.user
        ).exists()

    is_author = request.user == post.author

    context = {
        'post': post,
        'is_author': is_author,
        'comments': comments,
        'comment_form': comment_form,
        'like_count': like_count,
        'has_liked': has_liked,
    }

    return render(
        request,
        'posts/post_detail.html',
        context
    )

@login_required
def edit_post(request, post_id):

    post = get_object_or_404(
        Post,
        id = post_id,
        author = request.user
    )

    if request.method == 'POST':
        form = PostForm(
            request.POST,
            request.FILES,
            instance=post, 
        )

        if form.is_valid():
            form.save()
            return redirect(
                "post_detail", post_id = post.id)
    else:
        form = PostForm(instance=post)

    return render(
        request, 'posts/edit_post.html',
        {
            'form': form,
            'post': post,
        })

@login_required
def delete_post(request, post_id):

    post = get_object_or_404(
        Post,
        id=post_id,
        author=request.user
    )

    if request.method == 'POST':

        post.delete()

        return redirect('home')

    return render(
        request,
        'posts/delete_post.html',
        {
            'post': post
        }
    )

@login_required
@require_POST
def add_comment(request, post_id):

    post = get_object_or_404(
        Post,
        id=post_id
    )

    form = CommentForm(request.POST)

    if form.is_valid():

        comment = form.save(commit=False)

        comment.author = request.user

        comment.post = post

        comment.save()

        return redirect(
            'post_detail',
            post_id=post.id
        )

    comments = post.comments.select_related('author').all()

    context = {
        'post': post,
        'is_author': request.user == post.author,
        'comments': comments,
        'comment_form': form,
    }

    return render(
        request,
        'posts/post_detail.html',
        context,
        status=400
    )

@login_required
@require_POST
def delete_comment(request, comment_id):

    comment = get_object_or_404(
        Comment,
        id=comment_id,
        author=request.user
    )

    post_id = comment.post_id

    comment.delete()

    return redirect(
        'post_detail',
        post_id=post_id
    )




@login_required
@require_POST
def toggle_like(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    like, created = Like.objects.get_or_create(
        post=post,
        user=request.user
    )

    if not created:
        like.delete()
        liked = False
    else:
        liked = True

    like_count = Like.objects.filter(post=post).count()

    # AJAX request: return data without redirecting
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'liked': liked,
            'like_count': like_count,
        })

    # Normal request: retain the existing redirect behaviour
    next_url = request.POST.get('next')

    if next_url and url_has_allowed_host_and_scheme(
        next_url,
        allowed_hosts={request.get_host()}
    ):
        return redirect(next_url)

    return redirect('post_detail', post_id=post.id)