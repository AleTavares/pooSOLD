### 1 - Análise: Violações dos Princípios SOLID no Código Inicial

O código original, embora funcional, viola vários princípios SOLID, o que o torna rígido e frágil.

  * **(S) Princípio da Responsabilidade Única (SRP - Single Responsibility Principle):**

      * **Violação:** A classe `ProcessadorDePedidos` tem múltiplas responsabilidades. Ela é responsável por (1) processar a lógica geral do pedido, (2) lidar com a lógica de múltiplos tipos de pagamento e (3) enviar notificações. Qualquer alteração na forma como os pagamentos são feitos ou como as notificações são enviadas exige uma alteração nesta mesma classe, que também cuida da orquestração do processo.

  * **(O) Princípio do Aberto/Fechado (OCP - Open/Closed Principle):**

      * **Violação:** A classe não está aberta para extensão e fechada para modificação. Para adicionar um novo método de pagamento (como Pix), é necessário **modificar** o código existente, adicionando um novo `elif` ao método `processar`. O mesmo vale para um novo método de notificação. O design ideal permitiria adicionar novas funcionalidades sem alterar o código já testado e em funcionamento.

  * **(D) Princípio da Inversão de Dependência (DIP - Dependency Inversion Principle):**

      * **Violação:** O módulo de alto nível (`ProcessadorDePedidos`) depende diretamente de implementações de baixo nível (as lógicas específicas de pagamento dentro dos blocos `if/elif`). O ideal seria que tanto os módulos de alto quanto os de baixo nível dependessem de abstrações (interfaces), e não de implementações concretas.

  * **(L) Princípio da Substituição de Liskov (LSP) e (I) Princípio da Segregação de Interfaces (ISP):**

      * Esses princípios não são diretamente violados de forma óbvia no código inicial, pois não há uma hierarquia de classes ou interfaces. No entanto, a estrutura com `if/elif` é um forte indicativo de que, se tentássemos introduzir herança, poderíamos facilmente violar o LSP. A refatoração para seguir o OCP e o DIP nos levará naturalmente a um design que respeita o LSP e o ISP.

-----

### 2 - Refatoração: Aplicando os 5 Princípios SOLID

A seguir está o código refatorado. A estratégia foi separar cada responsabilidade em sua própria classe e usar abstrações (classes abstratas em Python) para permitir a extensão e inverter as dependências.

```python
# sistema_pedidos_refatorado.py

from abc import ABC, abstractmethod

# --- DEFINIÇÃO DAS ABSTRAÇÕES (INTERFACES) ---
# Em conformidade com DIP, dependemos de abstrações.

class MetodoPagamento(ABC):
    """
    Interface para um método de pagamento. (ISP)
    Define um contrato único e coeso: pagar.
    """
    @abstractmethod
    def pagar(self, pedido: dict):
        pass

class MetodoNotificacao(ABC):
    """
    Interface para um método de notificação. (ISP)
    Define um contrato único e coeso: enviar.
    """
    @abstractmethod
    def enviar(self, pedido: dict):
        pass

# --- IMPLEMENTAÇÕES CONCRETAS DOS MÉTODOS DE PAGAMENTO ---
# Em conformidade com OCP, podemos adicionar novas classes sem alterar o código existente.

class PagamentoCartaoCredito(MetodoPagamento):
    """Implementação concreta para pagamento com cartão de crédito. (SRP)"""
    def pagar(self, pedido: dict):
        print(f"Pagando R$ {pedido['valor']:.2f} com cartão de crédito...")
        # Lógica específica para pagamento com cartão

class PagamentoBoleto(MetodoPagamento):
    """Implementação concreta para pagamento com boleto. (SRP)"""
    def pagar(self, pedido: dict):
        print(f"Gerando boleto no valor de R$ {pedido['valor']:.2f}...")
        # Lógica específica para pagamento com boleto

# --- IMPLEMENTAÇÃO CONCRETA DO MÉTODO DE NOTIFICAÇÃO ---
# Em conformidade com OCP.

class NotificacaoEmail(MetodoNotificacao):
    """Implementação concreta para notificação por e-mail. (SRP)"""
    def enviar(self, pedido: dict):
        print(f"Enviando e-mail de confirmação para {pedido['cliente_email']}...")
        # Lógica para enviar e-mail

# --- CLASSE ORQUESTRADORA DE ALTO NÍVEL ---

class ProcessadorDePedidos:
    """
    Esta classe agora tem uma única responsabilidade: orquestrar o processo. (SRP)
    Ela depende de abstrações injetadas, não de implementações. (DIP)
    """
    def __init__(self, metodo_pagamento: MetodoPagamento, metodo_notificacao: MetodoNotificacao):
        self.metodo_pagamento = metodo_pagamento
        self.metodo_notificacao = metodo_notificacao

    def processar(self, pedido: dict):
        print(f"Processando o pedido #{pedido['id']} no valor de R$ {pedido['valor']:.2f}...")

        # Delega a responsabilidade de pagamento para o objeto injetado
        self.metodo_pagamento.pagar(pedido)

        # Delega a responsabilidade de notificação para o objeto injetado
        self.metodo_notificacao.enviar(pedido)

        pedido['status'] = 'concluido'
        print("Pedido concluído!")


# --- COMO O CLIENTE USARIA O CÓDIGO ---
if __name__ == "__main__":
    # Pedido 1: Cartão de Crédito e E-mail
    meu_pedido = {
        'id': 123,
        'valor': 150.75,
        'cliente_email': 'cliente@exemplo.com',
        'cliente_telefone': '11999998888',
        'status': 'pendente'
    }

    # Injeção de Dependências: criamos as implementações e as "injetamos" no processador
    processador_cartao = ProcessadorDePedidos(
        metodo_pagamento=PagamentoCartaoCredito(),
        metodo_notificacao=NotificacaoEmail()
    )
    processador_cartao.processar(meu_pedido)

    print("-" * 20)

    # Pedido 2: Boleto e E-mail
    meu_pedido_2 = meu_pedido.copy()
    meu_pedido_2['id'] = 456
    
    processador_boleto = ProcessadorDePedidos(
        metodo_pagamento=PagamentoBoleto(),
        metodo_notificacao=NotificacaoEmail()
    )
    processador_boleto.processar(meu_pedido_2)

```

### 3 - Explicação da Refatoração e Conexão com os Princípios SOLID

As mudanças aplicadas resolvem as violações identificadas da seguinte forma:

1.  **Princípio da Responsabilidade Única (SRP):**

      * **Como foi resolvido:** A lógica foi dividida em classes menores e coesas. Agora temos `PagamentoCartaoCredito` e `PagamentoBoleto` cuidando exclusivamente dos pagamentos, `NotificacaoEmail` cuidando apenas de notificações, e `ProcessadorDePedidos` atuando somente como um orquestrador do fluxo. Cada classe tem um, e apenas um, motivo para mudar.

2.  **Princípio do Aberto/Fechado (OCP):**

      * **Como foi resolvido:** O sistema agora está aberto para extensão, mas fechado para modificação. Se precisarmos adicionar um novo método de pagamento (ex: Pix), não alteramos a classe `ProcessadorDePedidos`. Em vez disso, criamos uma nova classe `PagamentoPix` que herda da abstração `MetodoPagamento`. O cliente do código pode então injetar uma instância de `PagamentoPix` no `ProcessadorDePedidos` sem que este precise saber que essa nova forma existe.

3.  **Princípio da Substituição de Liskov (LSP):**

      * **Como foi resolvido:** Ao criar as abstrações `MetodoPagamento` e `MetodoNotificacao`, garantimos que qualquer classe filha (como `PagamentoCartaoCredito` ou a futura `PagamentoPix`) pode ser substituída pela classe pai sem quebrar o comportamento do `ProcessadorDePedidos`. O processador simplesmente chama o método `pagar()`, confiando que qualquer objeto do tipo `MetodoPagamento` terá esse método e se comportará conforme o esperado.

4.  **Princípio da Segregação de Interfaces (ISP):**

      * **Como foi resolvido:** Criamos interfaces (classes abstratas) muito específicas e enxutas. `MetodoPagamento` tem apenas o método `pagar`, e `MetodoNotificacao` tem apenas `enviar`. Isso evita que uma classe seja forçada a implementar métodos que não utiliza, mantendo os contratos pequenos e focados.

5.  **Princípio da Inversão de Dependência (DIP):**

      * **Como foi resolvido:** Esta é a mudança mais crucial. A classe de alto nível `ProcessadorDePedidos` não depende mais de implementações concretas. Em vez disso, ela depende das abstrações `MetodoPagamento` e `MetodoNotificacao`. As implementações concretas (como `PagamentoBoleto`) também dependem da mesma abstração. As dependências são "injetadas" através do construtor (`__init__`), um padrão comum conhecido como **Injeção de Dependência**.

-----

### Bônus: Demonstrando a Flexibilidade do Novo Design

Agora, vamos adicionar um método de pagamento **Pix** e um de notificação via **SMS** para provar que nosso sistema é extensível sem a necessidade de modificar o código existente.

**1. Crie as novas implementações:**

```python
# sistema_pedidos_refatorado.py (continuação)

# --- NOVAS IMPLEMENTAÇÕES (BÔNUS) ---

class PagamentoPix(MetodoPagamento):
    """NOVA implementação de pagamento. O sistema se estende sem modificação. (OCP)"""
    def pagar(self, pedido: dict):
        print(f"Gerando QR Code Pix para o valor de R$ {pedido['valor']:.2f}...")
        # Lógica específica para pagamento com Pix

class NotificacaoSMS(MetodoNotificacao):
    """NOVA implementação de notificação. (OCP)"""
    def enviar(self, pedido: dict):
        print(f"Enviando SMS de confirmação para {pedido['cliente_telefone']}...")
        # Lógica para enviar SMS
```

**2. Use as novas funcionalidades no código cliente:**

```python
# --- Como o cliente usaria o código (continuação com bônus) ---
if __name__ == "__main__":
    # ... (código anterior) ...

    print("=" * 20)
    print("DEMONSTRAÇÃO DO BÔNUS")
    print("=" * 20)

    # Pedido 3: Pix e SMS
    meu_pedido_3 = meu_pedido.copy()
    meu_pedido_3['id'] = 789
    
    # Nenhuma linha de código foi alterada nas classes principais.
    processador_pix_sms = ProcessadorDePedidos(
        metodo_pagamento=PagamentoPix(),
        metodo_notificacao=NotificacaoSMS()
    )
    processador_pix_sms.processar(meu_pedido_3)
```

Como pode ser visto, adicionamos duas novas funcionalidades complexas (Pix e SMS) ao sistema apenas criando novas classes. A classe `ProcessadorDePedidos` permaneceu intocada, provando que o design agora é robusto, flexível e verdadeiramente aderente aos princípios SOLID.