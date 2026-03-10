class ProveedorPagosExterno:
    def executeTransaction(self, user, amount, currency):
        print(f"[API EXTERNA] Cobrando {amount} {currency} a la tarjeta de {user}...")
        
        # Simulamos que la transacción en el banco fue exitosa
        return {
            "resultCode": "SUCCESS",
            "authId": "TXN-987654321",
            "timestamp": "2026-03-09T10:00:00Z"
        }