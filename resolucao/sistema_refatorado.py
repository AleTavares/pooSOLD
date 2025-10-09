from abc import ABC, abstractmethod

class Pagamento(ABC):
    @abstractmethod
    def pagar(self, pedido):
        pass


class Notificacao(ABC):
    @abstractmethod
    def notificar(self, pedido):
        pass

class PagamentoCartaoCredito(Pagamento):
    def pagar(self, pedido):
        print(f"Pagando R$ {pedido['valor']:.2f} com cartão de crédito...")

class PagamentoBoleto(Pagamento):
    def pagar(self, pedido):
        print(f"Gerando boleto no valor de R$ {pedido['valor']:.2f}...")        

class PagamentoPix(Pagamento):
    def pagar(self, pedido):
        print(f"Pagando R$ {pedido['valor']:.2f} via Pix...")

class NotificacaoEmail(Notificacao):
    def notificar(self, pedido):
        print(f"Enviando e-mail para {pedido['cliente_email']}...")

class NotificacaoSMS(Notificacao):
    def notificar(self, pedido):
        print(f"Enviando SMS para {pedido['cliente_email']}...")

class ProcessadorDePedidos:
    def __init__(self, metodo_pagamento: Pagamento, metodo_notificacao: Notificacao):
        self.metodo_pagamento = metodo_pagamento
        self.metodo_notificacao = metodo_notificacao

def processar(self, pedido):
        print(f"Processando pedido #{pedido['id']} no valor de R$ {pedido['valor']:.2f}...")
        self.metodo_pagamento.pagar(pedido)
        self.metodo_notificacao.notificar(pedido)
        pedido['status'] = 'concluído'
        print("Pedido concluído!\n")


if __name__ == "__main__":
    pedido1 = {
        'id': 123,
        'valor': 150.75,
        'cliente_email': 'cliente@exemplo.com',
        'status': 'pendente'
    }

processador1 = ProcessadorDePedidos(PagamentoCartaoCredito(), NotificacaoEmail())
processador1.processar(pedido1)

pedido2 = pedido1.copy()
pedido2['id'] = 456
processador2 = ProcessadorDePedidos(PagamentoBoleto(), NotificacaoSMS())
processador2.processar(pedido2)

pedido3 = pedido1.copy()
pedido3['id'] = 789
processador3 = ProcessadorDePedidos(PagamentoPix(), NotificacaoEmail())
processador3.processar(pedido3)