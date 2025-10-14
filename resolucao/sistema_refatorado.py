# sistema_refatorado.py (com o novo cenário)

from pedido import Pedido
from processador_pedidos import ProcessadorPedidos
from cartao_credito import CartaoCredito
from boleto import Boleto
from email import Email
from sms import SMS
from pix import Pix  # Importa a nova classe

# --- Cenário 1: Cliente paga com Cartão de Crédito e recebe notificação por E-mail ---
print("--- Cenário 1 ---")
pedido_cartao = Pedido(101, 199.90, "cliente1@email.com", "Pendente")

processador_email = ProcessadorPedidos(
    servico_pagamento=CartaoCredito(),
    servico_notificacao=Email()
)
processador_email.processar(pedido_cartao)
print("-" * 20)


# --- Cenário 2: Cliente paga com Boleto e recebe notificação por SMS ---
print("\n--- Cenário 2 ---")
pedido_boleto = Pedido(102, 85.50, "cliente2@email.com", "Pendente")

processador_sms = ProcessadorPedidos(
    servico_pagamento=Boleto(),
    servico_notificacao=SMS()
)
processador_sms.processar(pedido_boleto)
print("-" * 20)


# --- Cenário BÔNUS: Cliente paga com Pix e recebe notificação por E-mail ---
print("\n--- Cenário BÔNUS ---")
pedido_pix = Pedido(103, 50.00, "cliente3@email.com", "Pendente")

# A classe ProcessadorPedidos é a mesma. Apenas injetamos a nova dependência!
processador_pix = ProcessadorPedidos(
    servico_pagamento=Pix(),
    servico_notificacao=Email()
)
processador_pix.processar(pedido_pix)
print("-" * 20)