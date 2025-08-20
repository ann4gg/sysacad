from app.models.tipo_documento import TipoDocumento
from app.repositories.tipo_documento_repositorio import TipoDocumentoRepository

class TipoDocumentoService:
    @staticmethod
    def crear(tipo_documento) -> TipoDocumento:
        return TipoDocumentoRepository.crear(tipo_documento)

    @staticmethod
    def buscar_por_id(dni: int) -> TipoDocumento | None:
        return TipoDocumentoRepository.buscar_por_id(dni)

    @staticmethod
    def buscar_todos() -> list[TipoDocumento]:
        return TipoDocumentoRepository.buscar_todos()

    @staticmethod
    def actualizar(tipo_documento) -> TipoDocumento | None:
        return TipoDocumentoRepository.actualizar(tipo_documento)

    @staticmethod
    def borrar_por_id(dni: int) -> TipoDocumento | None:
        return TipoDocumentoRepository.borrar_por_id(dni)