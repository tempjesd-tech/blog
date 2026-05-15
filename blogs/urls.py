"""Define padrões de URL para blogs."""
from django.urls import path
from . import views

app_name = 'blogs'

urlpatterns = [
	#Página inicial
	path('', views.index, name='index'),
	#Página para adcionar novo post
	path('new_post/', views.new_post, name='new_post'),
	#Página para editar um post existente
	path('edit_post/<int:post_id>/', views.edit_post, name='edit_post'),
]
