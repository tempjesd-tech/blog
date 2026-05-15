from django.shortcuts import render, redirect
from .models import BlogPost
from .forms import BlogPostForm
from django.contrib.auth.decorators import login_required
from django.urls import reverse

# Create your views here.

@login_required
def index(request):
	"""A página inicial do blog."""
	posts = BlogPost.objects.filter(owner=request.user).order_by('-date_added')
	
	context = {'posts': posts}
	return render(request, 'blogs/index.html', context)

@login_required
def new_post(request):
	"""Adiciona um novo post."""
	if request.method != 'POST':
		form = BlogPostForm()
	else:
		form = BlogPostForm(data=request.POST)
		if form.is_valid():
			new_post = form.save(commit=False)
			new_post.owner = request.user
			new_post.save()
			return redirect('blogs:index')
	context = {'form': form}
	return render(request, 'blogs/new_post.html', context)
	
@login_required
def edit_post(request, post_id):
	"""Edita um post existente."""
	post = BlogPost.objects.get(id=post_id)
	
	if request.method != 'POST':
		#Preenche o formulário com os dados atuais do post
		form = BlogPostForm(instance=post)
	else:
		form = BlogPostForm(instance=post, data=request.POST)
		if form.is_valid():
			form.save()
			return redirect('blogs:index')
			
	context = {'post': post, 'form': form}
	return render(request, 'blogs/edit_post.html', context)
