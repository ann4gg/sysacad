def setUp(self):
    self.app = create_app()  # Sin argumentos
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
