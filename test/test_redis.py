import unittest
import os
from app import create_app, cache

class RedisCacheTestCase(unittest.TestCase):
    def setUp(self):
        # Aseguramos contexto de desarrollo/producción donde Redis está configurado
        os.environ['FLASK_CONTEXT'] = 'development'
        self.app = create_app()
        self.client = self.app.test_client()
        self.app.app_context().push()

    def test_redis_cache_initialization(self):
        # Verifica que el cache esté inicializado
        self.assertIsNotNone(cache)

        # Intenta setear y obtener un valor de prueba
        cache.set('test_key', 'test_value')
        value = cache.get('test_key')
        self.assertEqual(value, 'test_value')

if __name__ == "__main__":
    unittest.main()
# This code is a test case for the Redis cache initialization in a Flask application.