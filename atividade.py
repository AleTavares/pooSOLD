from abc import ABC, abstractmethod

class MetodoPagamento(ABC):
    @abstractmethod
    def pagar(self, pedido):
        pass

class PagamentoCartaoCredito(MetodoPagamento):
    def pagar(self, pedido):
        print(f"Realizando cobrança de R$ {pedido['valor']:.2f} no cartão de crédito...")

class PagamentoBoleto(MetodoPagamento):
    def pagar(self, pedido):
        print(f"Emitindo boleto no valor de R$ {pedido['valor']:.2f}...")

class PagamentoPix(MetodoPagamento):
    def pagar(self, pedido):
        print(f"Processando pagamento via Pix de R$ {pedido['valor']:.2f}...")
        print(f"Disparando aviso automático para {pedido['cliente_email']}...")  # observação sobre notificação embutida

class MetodoNotificacao(ABC):
    @abstractmethod
    def notificar(self, pedido):
        pass

class NotificacaoEmail(MetodoNotificacao):
    def notificar(self, pedido):
        print(f"Enviando e-mail de confirmação para {pedido['cliente_email']}...")

class NotificacaoSMS(MetodoNotificacao):
    def notificar(self, pedido):
        print(f"Enviando SMS de confirmação ao cliente...")

class ProcessadorDePedidos:
    def __init__(self, metodo_pagamento: MetodoPagamento, metodo_notificacao: MetodoNotificacao):
        self.metodo_pagamento = metodo_pagamento
        self.metodo_notificacao = metodo_notificacao

    def processar(self, pedido):
        print(f"Iniciando processamento do pedido #{pedido['id']} — valor R$ {pedido['valor']:.2f}...")
        self.metodo_pagamento.pagar(pedido)
        self.metodo_notificacao.notificar(pedido)
        pedido['status'] = 'concluido'
        print("Pedido finalizado!")

if __name__ == "__main__":
    pedido_1 = {
        'id': 123,
        'valor': 150.75,
        'cliente_email': 'cliente@exemplo.com',
        'status': 'pendente'
    }

    processador = ProcessadorDePedidos(PagamentoCartaoCredito(), NotificacaoEmail())
    processador.processar(pedido_1)

    print("-" * 20)

    pedido_2 = pedido_1.copy()
    pedido_2['id'] = 456
    processador = ProcessadorDePedidos(PagamentoBoleto(), NotificacaoSMS())
    processador.processar(pedido_2)

    print("-" * 20)

    pedido_3 = {
        'id': 789,
        'valor': 200.00,
        'cliente_email': 'cliente3@exemplo.com',
        'status': 'pendente'
    }

    processador = ProcessadorDePedidos(PagamentoPix(), NotificacaoEmail())
    processador.processar(pedido_3)