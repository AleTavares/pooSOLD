from pamento import Pagamento

class CartaoCredito(Pagamento):
    def __init__(self):
        super().__init__("Cartão de Crédito")