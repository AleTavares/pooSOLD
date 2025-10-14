from pamento import Pagamento

class Boleto(Pagamento):
    def __init__(self):
        super().__init__("Boleto")
    
    def pagar(self, valor):
        print(f"Gerando boleto no valor de R$ {valor:.2f}...")