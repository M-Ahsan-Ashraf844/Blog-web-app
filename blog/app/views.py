from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout
from .models import Post
from .forms import Modelform

# Blog View
@login_required
def blog(request):
    posts=Post.objects.all()
    return render(request, 'blog.html',{'posts':posts})

# Profile View
@login_required
def profile(request):
    posts = Post.objects.filter(user=request.user)
    if request.method == 'POST':
        form = Modelform(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.user = request.user
            post.save()
            return redirect('profile')
    else:
        form = Modelform()

    return render(request, 'profile.html', {'form': form, 'posts': posts})

# User Login View
def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('blog')
    else:
        form = AuthenticationForm(initial={'username':'','password':''})

    return render(request, 'login.html', {'form': form})

# User Signup View
def user_signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('blog')
    else:
        form = UserCreationForm(initial={'username':'','password1':'','password2':''})

    return render(request, 'signup.html', {"form": form})
def views_logout(request):
    logout(request)
    return redirect('login')
def delete(request,post_id):
    post=get_object_or_404(Post,id=post_id)
    post.delete()
    return redirect('profile')


def update(request, post_id):
    post = get_object_or_404(Post, id=post_id) 
    
    if request.method == "POST":
        form = Modelform(request.POST, request.FILES, instance=post) 
        if form.is_valid():
            form.save()  
            return redirect('profile')  
    else:
        form = Modelform(instance=post)

    return render(request, 'profile.html', {'form': form})  

def search(request):
    q = request.GET.get('query', '')
    result=Post.objects.filter(textarea__icontains=q)
    return render(request, 'search.html', {'results': result})  
    