
from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse

from .models import Post


class PostTests(TestCase):

    def setUp(self):
        self.usuario1 = User.objects.create_user(
            username="usuario1",
            password="ClaveSegura123"
        )

        self.usuario2 = User.objects.create_user(
            username="usuario2",
            password="ClaveSegura123"
        )

        self.post = Post.objects.create(
            titulo="Mi primera publicación",
            contenido="Contenido de prueba",
            autor=self.usuario1,
            estado="publicado"
        )

    def test_crear_post_asigna_automaticamente_el_autor(self):
        self.client.login(
            username="usuario1",
            password="ClaveSegura123"
        )

        respuesta = self.client.post(
            reverse("crear_post"),
            {
                "titulo": "Nueva publicación",
                "contenido": "Contenido nuevo",
                "estado": "publicado"
            }
        )

        self.assertEqual(respuesta.status_code, 302)

        post = Post.objects.get(titulo="Nueva publicación")

        self.assertEqual(post.autor, self.usuario1)

    def test_usuario_no_puede_editar_post_ajeno(self):
        self.client.login(
            username="usuario2",
            password="ClaveSegura123"
        )

        respuesta = self.client.get(
            reverse("editar_post", args=[self.post.pk])
        )

        self.assertEqual(respuesta.status_code, 404)

    def test_usuario_no_puede_eliminar_post_ajeno(self):
        self.client.login(
            username="usuario2",
            password="ClaveSegura123"
        )

        respuesta = self.client.post(
            reverse("eliminar_post", args=[self.post.pk])
        )

        self.assertEqual(respuesta.status_code, 404)
        self.assertTrue(Post.objects.filter(pk=self.post.pk).exists())

    def test_usuario_puede_editar_su_propio_post(self):
        self.client.login(
            username="usuario1",
            password="ClaveSegura123"
        )

        respuesta = self.client.post(
            reverse("editar_post", args=[self.post.pk]),
            {
                "titulo": "Título actualizado",
                "contenido": "Contenido actualizado",
                "estado": "publicado"
            }
        )

        self.assertEqual(respuesta.status_code, 302)

        self.post.refresh_from_db()

        self.assertEqual(self.post.titulo, "Título actualizado")

    def test_usuario_puede_eliminar_su_propio_post(self):
        self.client.login(
            username="usuario1",
            password="ClaveSegura123"
        )

        respuesta = self.client.post(
            reverse("eliminar_post", args=[self.post.pk])
        )

        self.assertEqual(respuesta.status_code, 302)
        self.assertFalse(Post.objects.filter(pk=self.post.pk).exists())
