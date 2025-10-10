from abc import ABC, abstractmethod

# ============================
# Interfaces / Abstrações
# ============================
class IPagamento(ABC):
    @abstractmethod
    def pagar(self, pedido):
        pass

class INotificacao(ABC):
    @abstractmethod
    def notificar(self, pedido):
        pass

# ============================
# Implementações de Pagamento
# ============================
class PagamentoCartaoCredito(IPagamento):
    def pagar(self, pedido):
        print(f"[Cartão] Pagando R$ {pedido['valor']:.2f} com cartão de crédito...")
        pedido['status_pagamento'] = 'pago'

class PagamentoBoleto(IPagamento):
    def pagar(self, pedido):
        print(f"[Boleto] Gerando boleto de R$ {pedido['valor']:.2f}...")
        pedido['status_pagamento'] = 'aguardando_pagamento'

class PagamentoPix(IPagamento):
    def pagar(self, pedido):
        print(f"[Pix] Pagando R$ {pedido['valor']:.2f} via Pix...")
        pedido['status_pagamento'] = 'pago'

# ============================
# Implementações de Notificação
# ============================
class NotificacaoEmail(INotificacao):
    def notificar(self, pedido):
        print(f"[E-mail] Enviando confirmação para {pedido['cliente_email']}...")

class NotificacaoSMS(INotificacao):
    def notificar(self, pedido):
        print(f"[SMS] Enviando mensagem para o cliente sobre pedido #{pedido['id']}...")

# ============================
# Classe Principal (Processador)
# ============================
class ProcessadorDePedidos:
    def __init__(self, metodo_pagamento: IPagamento, metodo_notificacao: INotificacao):
        self.metodo_pagamento = metodo_pagamento
        self.metodo_notificacao = metodo_notificacao

    def processar(self, pedido: dict):
        print(f"Processando pedido #{pedido['id']} no valor de R$ {pedido['valor']:.2f}")
        self.metodo_pagamento.pagar(pedido)
        self.metodo_notificacao.notificar(pedido)
        pedido['status'] = 'concluido'
        print(f"✅ Pedido #{pedido['id']} concluído (status_pagamento: {pedido.get('status_pagamento')})\n")

# ============================
# Exemplo de uso
# ============================
if __name__ == "__main__":
    pedido1 = {'id': 101, 'valor': 150.75, 'cliente_email': 'cliente1@exemplo.com', 'status': 'pendente'}
    processador1 = ProcessadorDePedidos(PagamentoCartaoCredito(), NotificacaoEmail())
    processador1.processar(pedido1)

    pedido2 = {'id': 102, 'valor': 200.50, 'cliente_email': 'cliente2@exemplo.com', 'status': 'pendente'}
    processador2 = ProcessadorDePedidos(PagamentoPix(), NotificacaoSMS())
    processador2.processar(pedido2)
