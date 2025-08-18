import unittest
import json
import os
from app import create_app, db
from app.models import Autoridad, Facultad
from app.resources.autoridad_resource import autoridad_bp  # Importar el blueprint

class AutoridadResourceTestCase(unittest.TestCase):

    def setUp(self):
        os.environ['FLASK_CONTEXT'] = 'testing'
        self.app = create_app()
        self.app.register_blueprint(autoridad_bp)  # Registrar el blueprint
        self.app_context = self.app.app_context()
        self.app_context.push()
        self.client = self.app.test_client()

        # Crear DB temporal y agregar una facultad completa
        db.create_all()
        facultad = Facultad(
            nombre="Facultad Test",
            sigla="FT",
            abreviatura="FT",
            directorio="Director Test",
            codigoPostal="5500",
            ciudad="San Rafael",
            domicilio="Calle Falsa 123",
            telefono="123456789",
            contacto="Contacto Test",
            email="facultad@test.com",
            id_universidad="5"
        )
        db.session.add(facultad)
        db.session.commit()
        self.facultad_id = facultad.id

    def tearDown(self):
        db.session.remove()
        db.drop_all()
        self.app_context.pop()

    def test_crear_autoridad(self):
        payload = {
            "nombre": "Autoridad Test",
            "cargo": "Director",
            "telefono": "111222333",
            "email": "autoridad@test.com",
            "id_facultad": self.facultad_id
        }
        response = self.client.post(
            '/autoridad',
            data=json.dumps(payload),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 201)
        data = json.loads(response.data)
        self.assertEqual(data['nombre'], "Autoridad Test")
        self.assertEqual(data['cargo'], "Director")

    def test_buscar_todas_autoridades(self):
        autoridad = Autoridad(
            nombre="Test 1",
            cargo="Director",
            telefono="111111",
            email="test1@test.com",
            id_facultad="5"
        )
        db.session.add(autoridad)
        db.session.commit()

        response = self.client.get('/autoridad')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertTrue(len(data) >= 1)

    def test_buscar_por_id_autoridad(self):
        autoridad = Autoridad(
            nombre="Test 2",
            cargo="Decano",
            telefono="222222",
            email="test2@test.com",
            id_facultad="5"
        )
        db.session.add(autoridad)
        db.session.commit()

        response = self.client.get(f'/autoridad/{autoridad.id}')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['nombre'], "Test 2")

    def test_borrar_autoridad(self):
        autoridad = Autoridad(
            nombre="Test 3",
            cargo="Secretario",
            telefono="333333",
            email="test3@test.com",
            id_facultad=self.facultad_id
        )
        db.session.add(autoridad)
        db.session.commit()

        response = self.client.delete(f'/autoridad/{autoridad.id}')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['mensaje'], "Autoridad borrada exitosamente" if 'mensaje' in data else None)

if __name__ == '__main__':
    unittest.main()
