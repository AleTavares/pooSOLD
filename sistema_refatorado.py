# sistema refatorado 

# A classe ProcessadorDePedidos faz várias coisas ao mesmo tempo: 
# Processa pedidos, trata pagamentos e envia notificações. Isso fere o princípio da responsabilidade única.

class Pagamento: #classe pai
    def pagar(self, pedido):
        raise NotImplementedError

class ProcessarPedido:
    def processar(self, pedido):
        # 1. Lógica de processamento do pedido
        print(f"Processando o pedido #{pedido['id']} no valor de R$ {pedido['valor']:.2f}...")

class PagamentoBoleto(Pagamento):
    def pagar(self, pedido):
        print(f"Processando pagamento do pedido #{pedido['id']} no valor de R$ {pedido['valor']:.2f} via boleto...")

class PagamentoPix(Pagamento):
    def pagar(self, pedido):
        print(f"Processando pagamento do pedido #{pedido['id']} no valor de R$ {pedido['valor']:.2f} via Pix...")

# Acima criamos uma interface Pagamento e duas classes que implementam essa interface: PagamentoBoleto e PagamentoPix...

# Usamos a interface Pagamento para definir o método pagar, que é implementado de maneira diferente em cada classe.

# A classe ProcessarPedido é responsável apenas por processar pedidos, seguindo o princípio da responsabilidade única.

# Assim, cada classe tem uma única responsabilidade, tornando o código mais modular e fácil de manter.

# E Não violando o princípio da SOLID.

class Notificacao: #classe pai
    def notificar(self, pedido):
        raise NotImplementedError
    
class NotificacaoEmail(Notificacao):
    def notificar(self, pedido):
        print(f"Enviando notificação por email para o email cadastrado sobre opedido #{pedido['id']}...")
        # Lógica para enviar notificação por email

class NotificacaoSMS(Notificacao):
    def notificar(self, pedido):
        print(f"Enviando notificação por SMS para o numero cadastrado sobre o pedido #{pedido['id']}...")
        # Lógica para enviar notificação por SMS

class ProcessadorDePedidos:
    def __init__(self, pagamento: Pagamento, notificacao: Notificacao):
        self.pagamento = pagamento
        self.notificacao = notificacao

    def processar(self, pedido):
        print(f"Processando pedido #{pedido['id']}...")
        self.pagamento.pagar(pedido)
        self.notificacao.notificar(pedido)
        pedido['status'] = 'concluido'
        print("Pedido concluído.")


if __name__ == "__main__":
    pedido1 = {
        'id': 1,
        'valor': 100.0,
        'cliente_email': 'cliente@example.com',
        'status': 'pendente'
    }

    # Processando um pedido com boleto
    pagamento_boleto = PagamentoBoleto()
    notificacao_email = NotificacaoEmail()
    processador_boleto = ProcessadorDePedidos(pagamento_boleto, notificacao_email)
    processador_boleto.processar(pedido1)

    print("-"*20)

    # Processando outro pedido com Pix
    pedido2 = pedido1.copy()
    pedido2['id'] = 456
    pagamento_pix = PagamentoPix()
    notificacao_sms = NotificacaoSMS()
    processador_pix = ProcessadorDePedidos(pagamento_pix, notificacao_sms)
    processador_pix.processar(pedido2)

    print("-"*20)

    # Processando mais um pedido com boleto
    pedido3 = pedido2.copy()
    pedido3['id'] = 122
    processador_boleto.processar(pedido3)