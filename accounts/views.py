from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from posts.models import Post
from .forms import RegisterForm, ProfileForm 


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)

            return redirect("home")

    else:
        form = RegisterForm()

    return render(request, "accounts/register.html", {"form": form})

def login_view(request):
    if request.user.is_authenticated:
        return redirect("home")
    
    error = None 

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("home")
        else:
            error = "Invalid username or password."

    return render(request, "accounts/login.html", {"error": error})

@login_required
def logout_view(request):

    if request.method == "POST":
        logout(request)

        return redirect("home")
    return redirect("home")


def profile_view(request, username):

    profile_user = get_object_or_404(
        User.objects.select_related('profile'),
        username=username
    )

    profile = profile_user.profile

    is_owner = request.user == profile_user

    posts = Post.objects.filter(
        author=profile_user
    ).order_by('-created_at')

    post_count = posts.count()

    context = {
        'profile_user': profile_user,
        'profile': profile,
        'is_owner': is_owner,
        'posts': posts,
        'post_count': post_count,
    }

    return render(
        request,
        'accounts/profile.html',
        context
    )


@login_required
def edit_profile(request):

    profile = request.user.profile

    if request.method == 'POST':

        form = ProfileForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if form.is_valid():

            form.save()

            return redirect(
                'profile',
                username=request.user.username
            )

    else:

        form = ProfileForm(instance=profile)

    return render(
        request,
        'accounts/edit_profile.html',
        {
            'form': form
        }
    )