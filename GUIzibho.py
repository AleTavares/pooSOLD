from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Protocol


@dataclass
class Pedido:
    id: int
    valor: float
    cliente_email: str
    status: str = "pendente"


# Abstrações (DIP, ISP)
class MetodoPagamento(ABC):
    @abstractmethod
    def pagar(self, pedido: Pedido) -> None:
        """Executa o pagamento do pedido."""


class Notificador(ABC):
    @abstractmethod
    def notificar(self, pedido: Pedido, mensagem: str) -> None:
        """Notifica o cliente sobre o pedido."""


# Implementações concretas de pagamento (OCP: podemos adicionar novas sem mudar Processador)
class PagamentoCartao(MetodoPagamento):
    def pagar(self, pedido: Pedido) -> None:
        # Lógica simulada de cobrança por cartão
        print(f"[Cartão] Pagando R$ {pedido.valor:.2f} para pedido #{pedido.id}...")


class PagamentoBoleto(MetodoPagamento):
    def pagar(self, pedido: Pedido) -> None:
        # Lógica simulada de geração de boleto
        print(f"[Boleto] Gerando boleto de R$ {pedido.valor:.2f} para pedido #{pedido.id}...")


class PagamentoPix(MetodoPagamento):
    def pagar(self, pedido: Pedido) -> None:
        # Nova forma de pagamento (Bônus) — pode ser adicionada sem alterar ProcessadorDePedidos
        print(f"[Pix] Processando PIX no valor de R$ {pedido.valor:.2f} para pedido #{pedido.id}...")


# Implementações concretas de notificação (OCP)
class NotificadorEmail(Notificador):
    def notificar(self, pedido: Pedido, mensagem: str) -> None:
        # Lógica simulada de envio de e-mail
        print(f"[Email] Para: {pedido.cliente_email} | Assunto: Pedido #{pedido.id} | {mensagem}")


class NotificadorSMS(Notificador):
    def notificar(self, pedido: Pedido, mensagem: str) -> None:
        # Nova forma de notificação (Bônus) — pode ser adicionada sem alterar ProcessadorDePedidos
        print(f"[SMS] Pedido #{pedido.id} | {mensagem}")


# ProcessadorDePedidos com responsabilidade única (SRP) e dependência de abstrações (DIP)
class ProcessadorDePedidos:
    def processar(self, pedido: Pedido, metodo_pagamento: MetodoPagamento, notificador: Notificador) -> None:
        # 1. Processamento do pedido (única responsabilidade: coordenar o fluxo)
        print(f"Processando o pedido #{pedido.id} no valor de R$ {pedido.valor:.2f}...")

        # 2. Delegar pagamento para a abstração (DIP)
        metodo_pagamento.pagar(pedido)

        # 3. Delegar notificação para a abstração (DIP)
        notificador.notificar(pedido, "Seu pedido foi confirmado!")

        # 4. Finalização
        pedido.status = "concluido"
        print("Pedido concluído!\n")


# Explicações rápidas (ligando para SOLID):
# SRP: ProcessadorDePedidos coordena o fluxo; pagamentos e notificações são responsabilidade de suas classes.
# OCP: Para adicionar Pix ou SMS não alteramos ProcessadorDePedidos — apenas adicionamos novas classes que implementam as abstrações.
# LSP: Todas as implementações de MetodoPagamento e Notificador podem ser usadas onde as abstrações são esperadas.
# ISP: Interfaces (abstrações) são pequenas e específicas (pagar / notificar).
# DIP: ProcessadorDePedidos depende de abstrações (MetodoPagamento, Notificador) e não de implementações concretas.


# Demonstração de uso — mostra como estender facilmente (Bônus)
if __name__ == "__main__":
    pedido1 = Pedido(id=123, valor=150.75, cliente_email="cliente@exemplo.com")
    pedido2 = Pedido(id=456, valor=200.00, cliente_email="outra@exemplo.com")
    pedido3 = Pedido(id=789, valor=50.00, cliente_email="pix@exemplo.com")

    processador = ProcessadorDePedidos()

    # Usando Cartão + Email
    processador.processar(pedido1, PagamentoCartao(), NotificadorEmail())

    # Usando Boleto + Email
    processador.processar(pedido2, PagamentoBoleto(), NotificadorEmail())

    # Usando Pix + SMS (novas funcionalidades adicionadas sem modificar ProcessadorDePedidos)
    processador.processar(pedido3, PagamentoPix(), NotificadorSMS())