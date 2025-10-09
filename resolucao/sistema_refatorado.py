class ProcessadorDePedidos:
    def processar(self, pedido, tipo_pagamento):
        # 1. Lógica de processamento do pedido
        print(f"Processando o pedido #{pedido['id']} no valor de R$ {pedido['valor']:.2f}...")

class Pagamento:
    def Pagar(self, tipo_pagamento,pedido):   
        # 2. Lógica de pagamento
        if tipo_pagamento == "cartao_credito":
            print(f"Pagando R$ {pedido['valor']:.2f} com cartão de crédito...")
            # Lógica específica para pagamento com cartão
        elif tipo_pagamento == "boleto":
            print(f"Gerando boleto no valor de R$ {pedido['valor']:.2f}...")
            # Lógica específica para pagamento com boleto

class Notificacao:
    def Notificar():            
        # 3. Lógica de notificação
        print(f"Enviando e-mail de confirmação para {pedido['cliente_email']}...")
        # Lógica para enviar e-mail

class Finalizacao:
    def Finalizar():    
        # 4. Finalização
        pedido['status'] = 'concluido'
        print("Pedido concluído!")


# --- Como o cliente usaria o código ---
if __name__ == "__main__":
    meu_pedido = {
        'id': 123,
        'valor': 150.75,
        'cliente_email': 'cliente@exemplo.com',
        'status': 'pendente'
    }

    processador = ProcessadorDePedidos()
    # Processando um pedido com cartão de crédito
    processador.processar(meu_pedido, "cartao_credito")

    print("-"*20)

    # Processando outro pedido com boleto
    meu_pedido_2 = meu_pedido.copy()
    meu_pedido_2['id'] = 456
    processador.processar(meu_pedido_2, "boleto")