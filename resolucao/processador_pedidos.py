from pedido import Pedido
from pamento import Pagamento
from notificacao import Notificacao

class ProcessadorPedidos:
    def __init__(self, servico_pagamento: Pagamento, servico_notificacao: Notificacao):
        self.servico_pagamento = servico_pagamento
        self.servico_notificacao = servico_notificacao

    def processar(self, pedido: Pedido):
        print(f"Processando pedido {pedido.id} para {pedido.cliente_email}...")
        
        # Delega a responsabilidade do pagamento para o serviço injetado
        self.servico_pagamento.pagar(pedido.valor)
        
        # Delega a responsabilidade da notificação
        mensagem = f"Pedido {pedido.id} no valor de R$ {pedido.valor:.2f} foi confirmado."
        self.servico_notificacao.notificar(mensagem)
        
        pedido.status = "Concluído"
        print("Processamento do pedido finalizado.")