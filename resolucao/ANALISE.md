# Análise das Violações SOLID e Justificativa da Refatoração

Este documento descreve as violações encontradas no código original e explica como a refatoração em `sistema_refatorado.py` resolve cada problema, seguindo os princípios SOLID.

## Violação dos princípios (código original)

- SRP (Single Responsibility Principle): A classe `ProcessadorDePedidos` fazia processamento de pedidos, lógica de pagamento e envio de notificações. Ou seja, mais de uma responsabilidade.

- OCP (Open/Closed Principle): Para adicionar um novo método de pagamento (ex: Pix) ou notificação (ex: SMS) era necessário modificar `ProcessadorDePedidos`, pois a lógica usava `if/elif` sobre strings.

- LSP (Liskov Substitution Principle): Não havia hierarquias/contratos para substituir implementações de pagamento/notificação; se houvesse, poderia ser difícil garantir substituibilidade.

- ISP (Interface Segregation Principle): Não aplicável diretamente, mas a ausência de interfaces/normais faz com que clientes dependam de coisas concretas em vez de contratos menores e específicos.

- DIP (Dependency Inversion Principle): `ProcessadorDePedidos` dependia de implementações concretas (lógica inline e strings) em vez de abstrações.


## Principais mudanças na refatoração

1. Abstrações: foram criadas duas interfaces (Classes abstratas) `Pagamento` e `Notificador`.
   - Cada método de pagamento implementa `Pagamento.pagar(pedido)`.
   - Cada forma de notificação implementa `Notificador.notificar(pedido, mensagem)`.

2. Estratégia/Injeção: `ProcessadorDePedidos.processar` recebe instâncias de `Pagamento` e `Notificador` e delega a elas a responsabilidade específica.

3. Implementações concretas: `CartaoCredito`, `Boleto`, `Pix`; `NotificadorEmail`, `NotificadorSMS`.

4. Validações mínimas e mensagens claras de erro quando o pedido é inválido.


## Como cada princípio SOLID é atendido

- SRP: cada classe tem uma única responsabilidade: processador orquestra, classes de pagamento lidam com pagamentos, notificadores lidam com comunicação.

- OCP: para adicionar uma nova forma de pagamento ou notificação, basta implementar a interface correspondente e instanciá-la — `ProcessadorDePedidos` não precisa ser alterado.

- LSP: qualquer implementação de `Pagamento` ou `Notificador` pode substituir outra, desde que respeite a assinatura do método abstrato (pagar / notificar). Assim, substituibilidade está garantida.

- ISP: as interfaces são enxutas (apenas os métodos necessários) e os clientes (processador) dependem apenas do que precisam.

- DIP: `ProcessadorDePedidos` depende de abstrações (`Pagamento` e `Notificador`) em vez de implementações concretas.


## Demonstração de extensão (Bônus)

- Adicionar `Pix`: implementamos a classe `Pix(Pagamento)` com seu `pagar`. Não alteramos `ProcessadorDePedidos`.
- Adicionar `NotificadorSMS`: implementamos `NotificadorSMS(Notificador)` com seu `notificar`. Também não alteramos `ProcessadorDePedidos`.

No arquivo `sistema_refatorado.py` há um bloco `if __name__ == '__main__'` que demonstra:
- Cartão + Email
- Boleto + Email
- Pix + SMS (bônus)


## Observações finais e próximos passos sugeridos

- Poderíamos adicionar testes unitários (pytest) para validar que cada implementação de `Pagamento` altera o estado esperado do pedido e que `Notificador` é chamado com a mensagem correta (mock).
- Em um sistema real, separaríamos a persistência de pedidos e usaríamos injeção de dependência via um contêiner ou fábrica para montar combinações de pagamento/notificação em runtime.

Arquivo referenciado: `resolucao/sistema_refatorado.py`
