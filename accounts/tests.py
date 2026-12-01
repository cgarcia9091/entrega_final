
from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse

from .models import Perfil


class CuentaTests(TestCase):

    def test_registro_crea_usuario_y_perfil(self):
        respuesta = self.client.post(
            reverse("registro"),
            {
                "username": "nuevo_usuario",
                "email": "usuario@email.com",
                "password1": "ClaveSegura123!",
                "password2": "ClaveSegura123!"
            }
        )

        self.assertEqual(respuesta.status_code, 302)

        usuario = User.objects.get(username="nuevo_usuario")

        self.assertTrue(
            Perfil.objects.filter(usuario=usuario).exists()
        )

    def test_inicio_sesion_correcto(self):
        User.objects.create_user(
            username="usuario_prueba",
            password="ClaveSegura123"
        )

        respuesta = self.client.post(
            reverse("login"),
            {
                "username": "usuario_prueba",
                "password": "ClaveSegura123"
            }
        )

        self.assertEqual(respuesta.status_code, 302)

    def test_usuario_puede_acceder_a_su_perfil(self):
        usuario = User.objects.create_user(
            username="usuario_perfil",
            password="ClaveSegura123"
        )

        Perfil.objects.create(usuario=usuario)

        self.client.login(
            username="usuario_perfil",
            password="ClaveSegura123"
        )

        respuesta = self.client.get(reverse("perfil"))

        self.assertEqual(respuesta.status_code, 200)

    def test_usuario_anonimo_no_puede_acceder_al_perfil(self):
        respuesta = self.client.get(reverse("perfil"))

        self.assertEqual(respuesta.status_code, 302)
        self.assertIn("/login/", respuesta.url)
