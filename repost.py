from abc import ABC, abstractmethod

class MetodoPagamento(ABC):
    @abstractmethod
    def pagar(self, pedido: dict) -> None:
        pass

class PagamentoCartaoCredito(MetodoPagamento):
    def pagar(self, pedido: dict) -> None:
        print(f"Pagando R$ {pedido['valor']:.2f} com cartão de crédito...")

class PagamentoBoleto(MetodoPagamento):
    def pagar(self, pedido: dict) -> None:
        print(f"Gerando boleto no valor de R$ {pedido['valor']:.2f}...")

class PagamentoPix(MetodoPagamento):
    def pagar(self, pedido: dict) -> None:
        # Mantemos apenas a lógica de pagamento aqui (SRP)
        print(f"Pagando R$ {pedido['valor']:.2f} via Pix...")
        print("Aguardando confirmação automática do pagamento via Pix...")

class MetodoNotificacao(ABC):
    @abstractmethod
    def notificar(self, pedido: dict) -> None:
        pass

class NotificacaoEmail(MetodoNotificacao):
    def notificar(self, pedido: dict) -> None:
        print(f"Enviando e-mail de confirmação para {pedido.get('cliente_email', 'email@desconhecido.com')}...")

class NotificacaoSMS(MetodoNotificacao):
    def notificar(self, pedido: dict) -> None:
        telefone = pedido.get('cliente_telefone')
        if telefone:
            print(f"Enviando SMS de confirmação para {telefone}...")
        else:
            print("Enviando SMS de confirmação para o cliente (telefone não informado)...")

class ProcessadorDePedidos:
    def __init__(self, metodo_pagamento: MetodoPagamento, metodo_notificacao: MetodoNotificacao):
        self.metodo_pagamento = metodo_pagamento
        self.metodo_notificacao = metodo_notificacao

    def processar(self, pedido: dict) -> None:
        if pedido.get('status') != 'pendente':
            print(f"Pedido #{pedido.get('id')} já está com status '{pedido.get('status')}'. Nenhuma ação realizada.")
            return

        print(f"Processando o pedido #{pedido['id']} no valor de R$ {pedido['valor']:.2f}...")
        self.metodo_pagamento.pagar(pedido)
        self.metodo_notificacao.notificar(pedido)
        pedido['status'] = 'concluido'
        print("Pedido concluído!")

if __name__ == "__main__":
    meu_pedido = {
        'id': 123,
        'valor': 150.75,
        'cliente_email': 'cliente@exemplo.com',
        'cliente_telefone': '+55 11 91234-5678',
        'status': 'pendente'
    }

    processador = ProcessadorDePedidos(PagamentoCartaoCredito(), NotificacaoEmail())
    processador.processar(meu_pedido)

    print("-" * 20)

    meu_pedido_2 = meu_pedido.copy()
    meu_pedido_2['id'] = 456
    meu_pedido_2['status'] = 'pendente'
    processador = ProcessadorDePedidos(PagamentoBoleto(), NotificacaoSMS())
    processador.processar(meu_pedido_2)

    print("-" * 20)

    meu_pedido_3 = meu_pedido.copy()
    meu_pedido_3['id'] = 789
    meu_pedido_3['status'] = 'pendente'
    processador = ProcessadorDePedidos(PagamentoPix(), NotificacaoEmail())
    processador.processar(meu_pedido_3)