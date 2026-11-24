from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # Registro
    path('registro/', views.registro, name='registro'),

    # Inicio y cierre de sesión
    path('login/', auth_views.LoginView.as_view(
        template_name='accounts/login.html'
    ), name='login'),

    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    # Perfil
    path('perfil/', views.ver_perfil, name='perfil'),
    path('perfil/editar/', views.editar_perfil, name='editar_perfil'),
]
