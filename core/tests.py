from django.test import TestCase


class ProyectoTests(TestCase):
    def test_admin_disponible(self):
        r = self.client.get('/admin/login/')
        self.assertEqual(r.status_code, 200)
