#sistema refatotado 

# A clase ProcessadorDePedidos faz varias coisas ao memos tempo, viola o principio da responsabilidade unica
# Processa pedidos trata de pagamento e notifica o cliente.
# Vamos refatorar o codigo para que cada classe tenha uma unica responsabilidade


from abc import ABC, abstractmethod

# --- Interfaces e Classes Abstratas ---

class MetodoPagamento(ABC):
    @abstractmethod
    def pagar(self, pedido):
        pass


class MetodoNotificacao(ABC):
    @abstractmethod
    def notificar(self, pedido):
        pass


# --- Implementações de Pagamento ---

class PagamentoCartaoCredito(MetodoPagamento):
    def pagar(self, pedido):
        print(f"Pagando R$ {pedido['valor']:.2f} com cartão de crédito...")


class PagamentoBoleto(MetodoPagamento):
    def pagar(self, pedido):
        print(f"Gerando boleto no valor de R$ {pedido['valor']:.2f}...")


class PagamentoPix(MetodoPagamento):  # Novo método de pagamento
    def pagar(self, pedido):
        print(f"Realizando pagamento via Pix no valor de R$ {pedido['valor']:.2f}...")


# --- Implementações de Notificação ---

class NotificacaoEmail(MetodoNotificacao):
    def notificar(self, pedido):
        print(f"Enviando e-mail de confirmação para {pedido['cliente_email']}...")


class NotificacaoSMS(MetodoNotificacao):  # Novo método de notificação
    def notificar(self, pedido):
        print(f"Enviando SMS de confirmação para o cliente do pedido #{pedido['id']}...")


# --- Classe Principal ---

class ProcessadorDePedidos:
    def __init__(self, metodo_pagamento: MetodoPagamento, metodo_notificacao: MetodoNotificacao):
        self.metodo_pagamento = metodo_pagamento
        self.metodo_notificacao = metodo_notificacao

    def processar(self, pedido):
        # 1. Lógica de processamento do pedido
        print(f"Processando o pedido #{pedido['id']} no valor de R$ {pedido['valor']:.2f}...")

        # 2. Realizar pagamento
        self.metodo_pagamento.pagar(pedido)

        # 3. Enviar notificação
        self.metodo_notificacao.notificar(pedido)

        # 4. Finalização
        pedido['status'] = 'concluido'
        print("Pedido concluído!")


# --- Demonstração do Sistema ---

if __name__ == "__main__":
    meu_pedido = {
        'id': 123,
        'valor': 150.75,
        'cliente_email': 'cliente@exemplo.com',
        'status': 'pendente'
    }

    # Processando com cartão de crédito e notificação por e-mail
    processador = ProcessadorDePedidos(PagamentoCartaoCredito(), NotificacaoEmail())
    processador.processar(meu_pedido)

    print("-" * 20)

    # Processando com boleto e notificação por SMS
    meu_pedido_2 = meu_pedido.copy()
    meu_pedido_2['id'] = 456
    processador = ProcessadorDePedidos(PagamentoBoleto(), NotificacaoSMS())
    processador.processar(meu_pedido_2)

    print("-" * 20)

    # Processando com Pix e notificação por e-mail
    meu_pedido_3 = meu_pedido.copy()
    meu_pedido_3['id'] = 789
    processador = ProcessadorDePedidos(PagamentoPix(), NotificacaoEmail())
    processador.processar(meu_pedido_3)