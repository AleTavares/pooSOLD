from abc import ABC, abstractmethod

class MetodoPagamento(ABC):

    @abstractmethod
    def pagar(self, pedido: dict):
        pass

class MetodoNotificacao(ABC):

    @abstractmethod
    def enviar(self, pedido: dict):
        pass

class PagamentoCartaoCredito(MetodoPagamento):

    def pagar(self, pedido: dict):
        print(f"Pagando R$ {pedido['valor']:.2f} com cartão de crédito...")

class PagamentoBoleto(MetodoPagamento):

    def pagar(self, pedido: dict):
        print(f"Gerando boleto no valor de R$ {pedido['valor']:.2f}...")

class NotificacaoEmail(MetodoNotificacao):

    def enviar(self, pedido: dict):
        print(f"Enviando e-mail de confirmação para {pedido['cliente_email']}...")

class ProcessadorDePedidos:

    def __init__(self, metodo_pagamento: MetodoPagamento, metodo_notificacao: MetodoNotificacao):
        self.metodo_pagamento = metodo_pagamento
        self.metodo_notificacao = metodo_notificacao

    def processar(self, pedido: dict):
        print(f"Processando o pedido #{pedido['id']} no valor de R$ {pedido['valor']:.2f}...")

        self.metodo_pagamento.pagar(pedido)

        self.metodo_notificacao.enviar(pedido)

        pedido['status'] = 'concluido'
        print("Pedido concluído!")

class PagamentoPix(MetodoPagamento):

    def pagar(self, pedido: dict):
        print(f"Gerando QR Code Pix para o valor de R$ {pedido['valor']:.2f}...")

class NotificacaoSMS(MetodoNotificacao):

    def enviar(self, pedido: dict):
        print(f"Enviando SMS de confirmação para {pedido['cliente_telefone']}...")

if __name__ == "__main__":

    meu_pedido = {
        'id': 123,
        'valor': 150.75,
        'cliente_email': 'cliente@exemplo.com',
        'cliente_telefone': '11999998888',
        'status': 'pendente'
    }

    processador_cartao = ProcessadorDePedidos(
        metodo_pagamento=PagamentoCartaoCredito(),
        metodo_notificacao=NotificacaoEmail()
    )
    processador_cartao.processar(meu_pedido)

    print("-" * 20)

    meu_pedido_2 = meu_pedido.copy()
    meu_pedido_2['id'] = 456
    
    processador_boleto = ProcessadorDePedidos(
        metodo_pagamento=PagamentoBoleto(),
        metodo_notificacao=NotificacaoEmail()
    )
    processador_boleto.processar(meu_pedido_2)

    print("=" * 20)

    meu_pedido_3 = meu_pedido.copy()
    meu_pedido_3['id'] = 789
    
    processador_pix_sms = ProcessadorDePedidos(
        metodo_pagamento=PagamentoPix(),
        metodo_notificacao=NotificacaoSMS()
    )
    processador_pix_sms.processar(meu_pedido_3)