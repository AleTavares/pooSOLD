class Pagamento:
    def __init__(self, tipo):
        self.tipo = tipo;

    def pagar(self, valor):
        print(f"Pagando R$ {valor:.2f} com {self.tipo}...")