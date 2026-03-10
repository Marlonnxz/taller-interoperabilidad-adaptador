from dominio import ServicioPago
from proveedor_paypal import PayPalAPI

class AdaptadorPayPal(ServicioPago):
    """
    Adaptador para la pasarela de PayPal.
    Traduce el contrato interno de pagos a los requerimientos específicos de la API de PayPal.
    """
    def __init__(self):
        self.api = PayPalAPI()

    def procesar_pago(self, cliente_id: str, monto: float) -> dict:
        # Simulamos la obtención de un email válido ya que PayPal no usa el cliente_id directamente
        email_cliente = f"{cliente_id}@dominio.com" 
        
        respuesta = self.api.send_payment(email=email_cliente, value=monto)
        
        estado_interno = "APROBADO" if respuesta.get("status") == 200 else "RECHAZADO"
        
        return {
            "estado": estado_interno,
            "codigoAutorizacion": respuesta.get("transaction_id", "N/A")
        }