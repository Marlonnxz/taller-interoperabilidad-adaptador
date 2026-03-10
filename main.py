from sistema import SistemaOrdenes
from adaptador import AdaptadorPagoExterno
from adaptador_paypal import AdaptadorPayPal

def main():
    print("--- ORDEN CON PROVEEDOR ORIGINAL ---")
    adaptador_principal = AdaptadorPagoExterno()
    sistema_1 = SistemaOrdenes(servicio_pago=adaptador_principal)
    sistema_1.procesar_orden(cliente_id="usuario_juan", monto=250.50)

    print("\n--- ORDEN CON NUEVO PROVEEDOR (PAYPAL) ---")
    adaptador_secundario = AdaptadorPayPal()
    sistema_2 = SistemaOrdenes(servicio_pago=adaptador_secundario)
    sistema_2.procesar_orden(cliente_id="usuario_maria", monto=999.00)

if __name__ == '__main__':
    main()