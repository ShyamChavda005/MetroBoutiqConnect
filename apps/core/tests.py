import importlib
import os
import tempfile

from django.conf import settings
from django.contrib.auth import get_user_model
from django.contrib.staticfiles import finders
from django.db import connection
from django.test import TestCase, override_settings
from django.urls import clear_url_caches, reverse

import MetroBoutiqueConnect.urls as project_urls


class Week1SetupTests(TestCase):
    def test_environment_and_storage_settings(self):
        self.assertTrue(settings.SECRET_KEY)
        self.assertNotEqual(settings.SECRET_KEY, 'your-default-secret-key')
        self.assertEqual(settings.STATIC_URL, '/static/')
        self.assertEqual(settings.MEDIA_URL, '/media/')
        self.assertTrue(settings.MEDIA_ROOT.exists())
        self.assertTrue(settings.STATICFILES_DIRS)
        with connection.cursor() as cursor:
            cursor.execute('SELECT 1')
            self.assertEqual(cursor.fetchone(), (1,))

    def test_all_week1_routes_return_200(self):
        routes = [
            '/',
            '/about/',
            '/contact/',
            '/accounts/login/',
            '/accounts/register/',
            '/administration/',
            '/cart/',
            '/categories/',
            '/inventory/',
            '/orders/',
            '/products/',
            '/promotions/',
            '/variants/',
            '/wishlist/',
            '/admin/login/',
        ]
        for route in routes:
            with self.subTest(route=route):
                response = self.client.get(route)
                self.assertEqual(response.status_code, 200)

    def test_base_template_authenticated_and_logout_route(self):
        user_model = get_user_model()
        user = user_model.objects.create_user(username='tester', password='test-password-123')
        self.client.force_login(user)

        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, reverse('logout'))

        logout_response = self.client.post(reverse('logout'))
        self.assertRedirects(logout_response, reverse('home'))

    def test_static_assets_exist_and_load_in_base_template(self):
        self.assertIsNotNone(finders.find('css/style.css'))
        self.assertIsNotNone(finders.find('js/script.js'))

        response = self.client.get(reverse('home'))
        self.assertContains(response, '/static/css/style.css')
        self.assertContains(response, '/static/js/script.js')

    @override_settings(DEBUG=True)
    def test_media_file_serving_in_debug(self):
        importlib.reload(project_urls)
        clear_url_caches()
        try:
            os.makedirs(settings.MEDIA_ROOT, exist_ok=True)
            with tempfile.TemporaryDirectory(dir=settings.MEDIA_ROOT) as tmpdir:
                file_path = os.path.join(tmpdir, 'probe.txt')
                with open(file_path, 'wb') as handle:
                    handle.write(b'media-ok')

                rel_path = os.path.relpath(file_path, settings.MEDIA_ROOT).replace('\\', '/')
                response = self.client.get(f'{settings.MEDIA_URL}{rel_path}')
                self.assertEqual(response.status_code, 200)
                content = b''.join(response.streaming_content)
                response.close()
                self.assertEqual(content, b'media-ok')
        finally:
            importlib.reload(project_urls)
            clear_url_caches()

    def test_responsive_base_layout_markers(self):
        response = self.client.get(reverse('home'))
        self.assertContains(response, 'name="viewport"')
        self.assertContains(response, 'width=device-width, initial-scale=1')
        self.assertContains(response, 'flex-wrap')
        self.assertContains(response, 'max-w-6xl')
        self.assertContains(response, 'md:grid-cols-2')
        self.assertContains(response, 'min-h-screen flex flex-col')
