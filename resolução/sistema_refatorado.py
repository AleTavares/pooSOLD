# sistema_pedidos_SOLID.py

from abc import ABC, abstractmethod


# --- Abstração para o pagamento (D - Dependency Inversion) ---
class Pagamento(ABC):
    @abstractmethod
    def pagar(self, pedido):
        pass


# --- Tipos concretos de pagamento (O - Open/Closed) ---
class PagamentoCartaoCredito(Pagamento):
    def pagar(self, pedido):
        print(f"Pagando R$ {pedido['valor']:.2f} com cartão de crédito...")


class PagamentoBoleto(Pagamento):
    def pagar(self, pedido):
        print(f"Gerando boleto no valor de R$ {pedido['valor']:.2f}...")


# --- Classe principal (S - Single Responsibility) ---
class ProcessadorDePedidos:
    def __init__(self, processador_pagamento: Pagamento):
        self.processador_pagamento = processador_pagamento

    def processar(self, pedido):
        # 1. Lógica de processamento do pedido
        print(f"Processando o pedido #{pedido['id']} no valor de R$ {pedido['valor']:.2f}...")

        # 2. Lógica de pagamento (delegada a outra classe)
        self.processador_pagamento.pagar(pedido)
        
        # 3. Lógica de notificação (mantida simples)
        self._enviar_confirmacao(pedido)

        # 4. Finalização
        pedido['status'] = 'concluido'
        print("Pedido concluído!")

    def _enviar_confirmacao(self, pedido):
        print(f"Enviando e-mail de confirmação para {pedido['cliente_email']}...")


# --- Como o cliente usaria o código ---
if __name__ == "__main__":
    meu_pedido = {
        'id': 123,
        'valor': 150.75,
        'cliente_email': 'cliente@exemplo.com',
        'status': 'pendente'
    }

    # Processando um pedido com cartão de crédito
    pagamento_cartao = PagamentoCartaoCredito()
    processador = ProcessadorDePedidos(pagamento_cartao)
    processador.processar(meu_pedido)

    print("-" * 20)

    # Processando outro pedido com boleto
    meu_pedido_2 = meu_pedido.copy()
    meu_pedido_2['id'] = 456
    pagamento_boleto = PagamentoBoleto()
    processador_boleto = ProcessadorDePedidos(pagamento_boleto)
    processador_boleto.processar(meu_pedido_2)
