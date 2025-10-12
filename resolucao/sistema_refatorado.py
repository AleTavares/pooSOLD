from abc import ABC, abstractmethod
from typing import Dict


class Pagamento(ABC):
    """Abstração para métodos de pagamento."""

    @abstractmethod
    def pagar(self, pedido: Dict) -> None:
        pass


class CartaoCredito(Pagamento):
    def pagar(self, pedido: Dict) -> None:
        print(f"[Pagamento] Pagando R$ {pedido['valor']:.2f} com cartão de crédito (transação simulada)...")


class Boleto(Pagamento):
    def pagar(self, pedido: Dict) -> None:
        print(f"[Pagamento] Gerando boleto no valor de R$ {pedido['valor']:.2f} (boleto simulado)...")


class Pix(Pagamento):
    def pagar(self, pedido: Dict) -> None:
        print(f"[Pagamento] Pagamento via Pix de R$ {pedido['valor']:.2f} realizado (simulação)...")


class Notificador(ABC):
    """Abstração para meios de notificação."""

    @abstractmethod
    def notificar(self, pedido: Dict, mensagem: str) -> None:
        pass


class NotificadorEmail(Notificador):
    def notificar(self, pedido: Dict, mensagem: str) -> None:
        destinatario = pedido.get('cliente_email')
        print(f"[Notificação] Enviando E-mail para {destinatario}: {mensagem}")


class NotificadorSMS(Notificador):
    def notificar(self, pedido: Dict, mensagem: str) -> None:
        celular = pedido.get('cliente_celular', '<sem número>')
        print(f"[Notificação] Enviando SMS para {celular}: {mensagem}")


class ProcessadorDePedidos:
    """Processa pedidos delegando pagamento e notificação a abstrações.

    - Não sabe detalhes de como o pagamento é realizado ou como a notificação
      é enviada (DIP).
    - Pode ser estendido com novos pagamentos/notificadores sem alteração (OCP).
    - Cada classe tem responsabilidade única (SRP).
    """

    def processar(self, pedido: Dict, pagamento: Pagamento, notificador: Notificador) -> None:
        # Validações mínimas
        if not pedido or 'id' not in pedido or 'valor' not in pedido:
            raise ValueError('Pedido inválido: precisa conter id e valor')

        print(f"Processando o pedido #{pedido['id']} no valor de R$ {pedido['valor']:.2f}...")

        # Delegar pagamento
        pagamento.pagar(pedido)

        # Delegar notificação
        mensagem = f"Seu pedido #{pedido['id']} de R$ {pedido['valor']:.2f} foi concluído."
        notificador.notificar(pedido, mensagem)

        # Finalização
        pedido['status'] = 'concluido'
        print("Pedido concluído!\n")


if __name__ == '__main__':
    # Demonstração: mostra que podemos combinar estratégias diferentes sem
    # alterar ProcessadorDePedidos ao adicionar Pix e SMS.
    pedido1 = {
        'id': 123,
        'valor': 150.75,
        'cliente_email': 'cliente@exemplo.com',
        'cliente_celular': '+5511999999999',
        'status': 'pendente'
    }

    pedido2 = {
        'id': 456,
        'valor': 299.90,
        'cliente_email': 'outra@exemplo.com',
        'cliente_celular': '+5511888888888',
        'status': 'pendente'
    }

    processador = ProcessadorDePedidos()

    # 1) Cartão + Email
    processador.processar(pedido1, CartaoCredito(), NotificadorEmail())

    # 2) Boleto + Email
    processador.processar(pedido2, Boleto(), NotificadorEmail())

    # 3) Bônus: Pix + SMS (não alteramos ProcessadorDePedidos)
    pedido3 = {'id': 789, 'valor': 49.90, 'cliente_email': 'pix@ex.com', 'cliente_celular': '+5511777777777', 'status': 'pendente'}
    processador.processar(pedido3, Pix(), NotificadorSMS())
