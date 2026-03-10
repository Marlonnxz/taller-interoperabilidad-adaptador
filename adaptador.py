from dominio import ServicioPago
from proveedor_externo import ProveedorPagosExterno

class AdaptadorPagoExterno(ServicioPago):
    """
    Adaptador para el proveedor de pagos principal externo.
    Aísla el sistema interno de la estructura inestable de la API de pagos.
    """
    def __init__(self):
        self.proveedor = ProveedorPagosExterno()

    def procesar_pago(self, cliente_id: str, monto: float) -> dict:
        # El proveedor externo exige la moneda. Se asume USD por regla de negocio actual.
        respuesta_externa = self.proveedor.executeTransaction(
            user=cliente_id, 
            amount=monto, 
            currency="USD"
        )
        
        estado_interno = "APROBADO" if respuesta_externa.get("resultCode") == "SUCCESS" else "RECHAZADO"
        
        return {
            "estado": estado_interno,
            "codigoAutorizacion": respuesta_externa.get("authId", "N/A")
        }