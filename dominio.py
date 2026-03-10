from abc import ABC, abstractmethod

class ServicioPago(ABC):
    """
    Interfaz que define el contrato estable para el procesamiento de pagos.
    Cualquier proveedor externo debe implementarla para ser usado en el sistema principal.
    """
    
    @abstractmethod
    def procesar_pago(self, cliente_id: str, monto: float) -> dict:
        """
        Procesa un pago y retorna el estado de la transacción.
        Debe retornar un diccionario con la estructura:
        { 'estado': str, 'codigoAutorizacion': str }
        """
        pass