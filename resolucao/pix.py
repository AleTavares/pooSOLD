from pamento import Pagamento

class Pix(Pagamento):
    def __init__(self):
        super().__init__("Pix")
    
    def pagar(self, valor):
        print(f"Gerando QR Code para pagamento com Pix no valor de R$ {valor:.2f}...")