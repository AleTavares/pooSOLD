# 1. Análise: Violações dos Princípios SOLID no Código Inicial

O código original (`sistema_pedidos.py`) viola principalmente três princípios SOLID:

### Princípio da Responsabilidade Única (SRP - Single Responsibility Principle):

* **Violação:** A classe `ProcessadorDePedidos` acumula múltiplas responsabilidades. Ela é responsável por (1) processar os dados do pedido, (2) lidar com a lógica de diferentes tipos de pagamento e (3) enviar notificações por e-mail.
* **Problema:** Se a lógica de pagamento com cartão de crédito mudar, ou se um novo detalhe for adicionado ao e-mail de notificação, a classe `ProcessadorDePedidos` precisará ser alterada. Uma classe deve ter apenas um motivo para mudar.

### Princípio Aberto/Fechado (OCP - Open/Closed Principle):

* **Violação:** A classe não está aberta para extensão e fechada para modificação.
* **Problema:** Para adicionar uma nova forma de pagamento (como Pix) ou um novo método de notificação (como SMS), é necessário alterar diretamente o método `processar`, adicionando novas estruturas condicionais (`elif`). Isso torna o código frágil e mais propenso a erros a cada nova funcionalidade.

### Princípio da Inversão de Dependência (DIP - Dependency Inversion Principle):

* **Violação:** O módulo de alto nível (`ProcessadorDePedidos`) depende diretamente de detalhes de baixo nível (lógicas específicas de pagamento e notificação).
* **Problema:** Não há abstrações. O processador está fortemente acoplado às implementações concretas de pagamento e notificação. O ideal seria que ele dependesse de abstrações (interfaces), e os detalhes (como Boleto ou Email) dependessem dessas mesmas abstrações.

---

# 2. Explicação da Refatoração Realizada

O conjunto de arquivos que você criou resolve de forma eficaz as violações identificadas. A nova arquitetura separa as responsabilidades e utiliza abstrações para desacoplar os componentes do sistema.

### Mudanças e Aplicação dos Princípios SOLID:

#### Separação de Responsabilidades (SRP):
* A responsabilidade de pagamento foi extraída para sua própria abstração (`pamento.py`) e classes concretas (`boleto.py`, `cartao_credito.py`). Cada classe agora tem a única responsabilidade de processar um tipo de pagamento.
* A responsabilidade de notificação foi movida para a abstração `Notificacao` (`notificacao.py`) e suas implementações (`email.py`, `sms.py`).
* A classe `Pedido` (`pedido.py`) agora apenas modela os dados do pedido.
* O `ProcessadorPedidos` (`processador_pedidos.py`) ficou com a única responsabilidade de orquestrar o fluxo do processo, delegando as tarefas de pagamento e notificação para outros objetos.

#### Abertura para Extensão e Fechamento para Modificação (OCP):
* Ao criar as abstrações `Pagamento` e `Notificacao`, o sistema agora pode ser estendido facilmente.
* Para adicionar uma nova forma de pagamento, basta criar uma nova classe que herde de `Pagamento` e implemente o método `pagar`. O `ProcessadorPedidos` não precisa ser modificado, pois ele não conhece as implementações concretas, apenas a abstração. Isso é perfeitamente demonstrado no arquivo `sistema_refatorado.py`.

#### Inversão de Dependência (DIP):
* A mudança mais importante foi a aplicação da **Injeção de Dependência** no construtor da classe `ProcessadorPedidos`.
* **Antes:** `ProcessadorPedidos` criava e controlava suas dependências internamente.
* **Agora:** `ProcessadorPedidos` recebe as dependências (`servico_pagamento` e `servico_notificacao`) de fora. Ele não depende mais de `Boleto` ou `Email`, mas sim das abstrações `Pagamento` e `Notificacao`. Isso inverte o controle e o fluxo de dependência.

#### Princípio da Substituição de Liskov (LSP):
* Sua nova estrutura respeita o LSP. Qualquer objeto de uma subclasse de `Pagamento` (como `Boleto` ou `CartaoCredito`) pode ser usado no lugar de um objeto `Pagamento` no `ProcessadorPedidos` sem quebrar a lógica do programa. O mesmo se aplica à `Notificacao`.

#### Princípio da Segregação de Interface (ISP):
* As interfaces (classes abstratas `Pagamento` e `Notificacao`) são pequenas e coesas. As classes que as implementam não são forçadas a ter métodos que não utilizam.