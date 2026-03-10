from dominio import ServicioPago

class SistemaOrdenes:
    """
    Sistema principal de órdenes. 
    Depende exclusivamente de la abstracción ServicioPago, aislando 
    la lógica de negocio de las implementaciones de proveedores externos.
    """
    def __init__(self, servicio_pago: ServicioPago):
        self.servicio_pago = servicio_pago

    def procesar_orden(self, cliente_id: str, monto: float) -> bool:
        print(f"Iniciando orden para {cliente_id} por ${monto}")
        
        resultado = self.servicio_pago.procesar_pago(cliente_id, monto)
        
        if resultado.get("estado") == "APROBADO":
            codigo = resultado.get("codigoAutorizacion", "N/A")
            print(f"Orden Exitosa. Código Auth: {codigo}")
            return True
            
        print("Orden fallida.")
        return False