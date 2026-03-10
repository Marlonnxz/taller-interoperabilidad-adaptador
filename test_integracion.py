import unittest
from sistema import SistemaOrdenes
from adaptador import AdaptadorPagoExterno

class TestIntegracionPagos(unittest.TestCase):
    """
    Suite de pruebas para validar la integración del sistema de órdenes
    con proveedores externos mediante el patrón Adaptador.
    """
    
    def setUp(self):
        # Arrange: Preparamos el entorno inyectando el adaptador al sistema
        self.adaptador = AdaptadorPagoExterno()
        self.sistema = SistemaOrdenes(servicio_pago=self.adaptador)

    def test_procesamiento_orden_aislado_del_proveedor(self):
        # Act: Ejecutamos el flujo principal
        resultado = self.sistema.procesar_orden(cliente_id="cliente_test_01", monto=500.0)
        
        # Assert: Verificamos que el sistema pudo procesar el pago sin conocer la API real
        self.assertTrue(resultado)

if __name__ == '__main__':
    unittest.main()