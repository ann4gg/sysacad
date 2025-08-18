import unittest
import os
from app import create_app
from flask import current_app
from app.models import Cargo

class CargoTestCase(unittest.TestCase):

    def setUp(self):
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.client = self.app.test_client()
        with self.app.app_context():
            db.create_all()
            # Aquí creás las entidades necesarias para el test, ej:
            categoria = CategoriaCargo(nombre="Administrativo")
            tipo_dedicacion = TipoDedicacion(nombre="Tiempo completo")
            db.session.add_all([categoria, tipo_dedicacion])
            db.session.commit()
            self.categoria_id = categoria.id_categoria
            self.tipo_nombre = tipo_dedicacion.nombre

    def tearDown(self):
        with self.app.app_context():
            db.session.remove()
            db.drop_all()

    def test_create_cargo(self):
        with self.app.app_context():
            cargo = Cargo(
                nombre="Cargo de Prueba",
                puntos="3",
                id_categoria=self.categoria_id,
                tipo_dedicacion=self.tipo_nombre
            )
            db.session.add(cargo)
            db.session.commit()
            self.cargo_id = cargo.id_cargo

    def test_get_cargo(self):
        with self.app.app_context():
            response = self.client.get(f'/cargos/{self.cargo_id}')
            self.assertEqual(response.status_code, 200)
            self.assertIn(b'Cargo de Prueba', response.data)

    def test_update_cargo(self):
        with self.app.app_context():
            response = self.client.put(f'/cargos/{self.cargo_id}', json={
                'nombre': 'Cargo de Prueba Actualizado'
            })
            self.assertEqual(response.status_code, 200)

    def test_delete_cargo(self):
        with self.app.app_context():
            response = self.client.delete(f'/cargos/{self.cargo_id}')
            self.assertEqual(response.status_code, 204)