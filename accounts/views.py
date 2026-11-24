from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import RegistroForm, PerfilForm
from .models import Perfil


# Registrar un nuevo usuario
def registro(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)

        if form.is_valid():
            usuario = form.save()
            Perfil.objects.create(usuario=usuario)
            return redirect('login')
    else:
        form = RegistroForm()

    return render(request, 'accounts/registro.html', {'form': form})


# Mostrar el perfil del usuario
@login_required
def ver_perfil(request):
    perfil, creado = Perfil.objects.get_or_create(usuario=request.user)

    return render(request, 'accounts/perfil.html', {
        'perfil': perfil
    })


# Editar el perfil del usuario
@login_required
def editar_perfil(request):
    perfil, creado = Perfil.objects.get_or_create(usuario=request.user)

    if request.method == 'POST':
        form = PerfilForm(request.POST, request.FILES, instance=perfil)

        if form.is_valid():
            form.save()
            return redirect('perfil')
    else:
        form = PerfilForm(instance=perfil)

    return render(request, 'accounts/editar_perfil.html', {
        'form': form
    })
