# -*- coding: utf-8 -*-
"""
sistema_refatorado.py

Refatoração do processamento de pedidos aplicando SOLID.
- SRP: cada classe tem uma responsabilidade única (pedido, pagamento, notificação, processamento).
- OCP: novas formas de pagamento/notificação entram como novas classes, sem mudar o processador.
- LSP: qualquer implementação de pagamento/notificador pode substituir sua abstração sem quebrar o fluxo.
- ISP: interfaces (abstrações) pequenas e focadas (Pagamento e Notificador).
- DIP: Processador depende de abstrações (interfaces), injetadas por composição.

Também inclui:
- Registro/plug-in simples para descoberta por nome (sem alterar o processador).
- Exemplos: cartão de crédito, boleto, (BÔNUS) Pix e (BÔNUS) SMS.
"""

from __future__ import annotations
from dataclasses import dataclass
from abc import ABC, abstractmethod
from typing import Dict, Callable, Type, Optional


# =========================
# Domínio
# =========================

@dataclass
class Pedido:
    id: int
    valor: float
    cliente_email: str
    cliente_telefone: Optional[str] = None
    status: str = "pendente"


# =========================
# Abstrações (ISP/DIP)
# =========================

class MetodoPagamento(ABC):
    @abstractmethod
    def pagar(self, pedido: Pedido) -> None:
        """Executa a cobrança do pedido (ou inicia a instrução de pagamento)."""
        raise NotImplementedError


class Notificador(ABC):
    @abstractmethod
    def notificar(self, pedido: Pedido, mensagem: str) -> None:
        """Envia uma notificação ao cliente."""
        raise NotImplementedError


# =========================
# Registro de plugins (OCP)
# =========================

_REG_PAGAMENTO: Dict[str, Callable[[], MetodoPagamento]] = {}
_REG_NOTIFICADOR: Dict[str, Callable[[], Notificador]] = {}


def registrar_pagamento(nome: str):
    """Decorator para registrar novos métodos de pagamento por nome."""
    def _wrap(cls: Type[MetodoPagamento]):
        _REG_PAGAMENTO[nome.lower()] = cls  # tipo: ignore[assignment]
        return cls
    return _wrap


def registrar_notificador(nome: str):
    """Decorator para registrar novos notificadores por nome."""
    def _wrap(cls: Type[Notificador]):
        _REG_NOTIFICADOR[nome.lower()] = cls  # tipo: ignore[assignment]
        return cls
    return _wrap


def criar_pagamento(nome: str) -> MetodoPagamento:
    factory = _REG_PAGAMENTO.get(nome.lower())
    if not factory:
        raise ValueError(f"Método de pagamento desconhecido: '{nome}'.")
    return factory()


def criar_notificador(nome: str) -> Notificador:
    factory = _REG_NOTIFICADOR.get(nome.lower())
    if not factory:
        raise ValueError(f"Notificador desconhecido: '{nome}'.")
    return factory()


# =========================
# Implementações concretas (SRP + LSP)
# =========================

@registrar_pagamento("cartao_credito")
class PagamentoCartaoCredito(MetodoPagamento):
    def pagar(self, pedido: Pedido) -> None:
        # Regra de negócio (ex.: gateway, tokenização, antifraude)
        print(f"[Pagamento] Cobrando R$ {pedido.valor:.2f} no cartão de crédito para o pedido #{pedido.id}.")


@registrar_pagamento("boleto")
class PagamentoBoleto(MetodoPagamento):
    def pagar(self, pedido: Pedido) -> None:
        # Regra de negócio (ex.: gerar linha digitável, data de vencimento)
        print(f"[Pagamento] Gerando boleto de R$ {pedido.valor:.2f} para o pedido #{pedido.id}.")


# BÔNUS: novo método sem alterar o processador
@registrar_pagamento("pix")
class PagamentoPix(MetodoPagamento):
    def pagar(self, pedido: Pedido) -> None:
        # Regra de negócio (ex.: criação de QR Code/txid)
        print(f"[Pagamento] Gerando chave/QR Pix para R$ {pedido.valor:.2f} no pedido #{pedido.id}.")


@registrar_notificador("email")
class NotificadorEmail(Notificador):
    def notificar(self, pedido: Pedido, mensagem: str) -> None:
        # Implementação simplificada (ex.: SMTP/serviço de e-mail)
        print(f"[Notificação/Email] Para {pedido.cliente_email}: {mensagem}")


# BÔNUS: novo notificador sem alterar o processador
@registrar_notificador("sms")
class NotificadorSMS(Notificador):
    def notificar(self, pedido: Pedido, mensagem: str) -> None:
        telefone = pedido.cliente_telefone or "<sem-telefone>"
        # Implementação simplificada (ex.: provedor SMS)
        print(f"[Notificação/SMS] Para {telefone}: {mensagem}")


# =========================
# Orquestração (DIP)
# =========================

class ProcessadorDePedidos:
    """
    Orquestra o fluxo de processamento do pedido a partir de dependências abstratas.
    """
    def __init__(self, metodo_pagamento: MetodoPagamento, notificador: Notificador):
        # DIP: depende de abstrações, não de classes concretas
        self._pagamento = metodo_pagamento
        self._notificador = notificador

    def processar(self, pedido: Pedido) -> None:
        self._validar(pedido)
        self._preparar(pedido)

        # Sem if/else por tipo: Strategy via abstração
        self._pagamento.pagar(pedido)

        # Atualiza status de forma explícita e única (SRP coeso)
        pedido.status = "concluido"

        # Notifica via abstração (Strategy)
        self._notificador.notificar(
            pedido,
            mensagem=f"Seu pedido #{pedido.id} foi concluído com sucesso!"
        )

        self._finalizar(pedido)

    def _validar(self, pedido: Pedido) -> None:
        if pedido.valor <= 0:
            raise ValueError("Valor do pedido deve ser maior que zero.")
        if pedido.status != "pendente":
            raise ValueError("Somente pedidos pendentes podem ser processados.")

    def _preparar(self, pedido: Pedido) -> None:
        print(f"[Processador] Preparando pedido #{pedido.id} (R$ {pedido.valor:.2f})...")

    def _finalizar(self, pedido: Pedido) -> None:
        print(f"[Processador] Pedido #{pedido.id} finalizado com status='{pedido.status}'.\n")


# =========================
# Exemplo de uso / Demo
# =========================

if __name__ == "__main__":
    # Pedido base
    base = Pedido(
        id=123,
        valor=150.75,
        cliente_email="cliente@exemplo.com",
        cliente_telefone="+55 11 90000-0000",
        status="pendente",
    )

    # 1) Cartão + Email
    pedido1 = Pedido(**{**base.__dict__, "id": 123, "status": "pendente"})
    proc1 = ProcessadorDePedidos(
        metodo_pagamento=criar_pagamento("cartao_credito"),
        notificador=criar_notificador("email"),
    )
    proc1.processar(pedido1)

    # 2) Boleto + Email
    pedido2 = Pedido(**{**base.__dict__, "id": 456, "status": "pendente"})
    proc2 = ProcessadorDePedidos(
        metodo_pagamento=criar_pagamento("boleto"),
        notificador=criar_notificador("email"),
    )
    proc2.processar(pedido2)

    # 3) (BÔNUS) Pix + SMS — sem tocar no ProcessadorDePedidos
    pedido3 = Pedido(**{**base.__dict__, "id": 789, "status": "pendente"})
    proc3 = ProcessadorDePedidos(
        metodo_pagamento=criar_pagamento("pix"),
        notificador=criar_notificador("sms"),
    )
    proc3.processar(pedido3)
