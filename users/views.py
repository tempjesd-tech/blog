from django.shortcuts import render, redirect
from django.http import HttpResponseRedirect

from django.contrib.auth import logout, login, authenticate
from django.contrib.auth.forms import UserCreationForm



# Create your views here.

def logout_view(request):
	"""Faz logout do usuario."""
	logout(request)
	return redirect('blogs:index')


def register(request):
	"""Faz o cadastro de um novo usuário."""
	if request.method != 'POST':
		#Exibe o formulário de cadastro em branco
		form = UserCreationForm()
	else:
		#Processa o formulário preenchido
		form = UserCreationForm(data=request.POST)
		if form.is_valid():
			new_user = form.save()
			#Faz login do usuário e o redireciona para a página inicial
			authenticated_user = authenticate(username=new_user.username, password=request.POST['password1'])
			login(request, authenticated_user)
			return HttpResponseRedirect(reverse('blogs:index'))
	
	context = {'form': form}
	return render(request, 'users/register.html', context)
