class PayPalAPI:
    def send_payment(self, email: str, value: float) -> dict:
        print(f"[PAYPAL] Enviando pago de ${value} a la cuenta {email}...")
        
        # Simula una respuesta de la API de PayPal
        return {
            "status": 200, 
            "transaction_id": "PP-99887766"
        }