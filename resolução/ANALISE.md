# Principios violados são :

 Single Responsibility Principle (Princípio da Responsabilidade Única)
 Uma classe deve ter apenas um motivo para mudar.
## Violação:
    A classe ProcessadorDePedidos está fazendo várias coisas ao mesmo tempo, processa o pedido, faz o pagamento, envia e-mail, e altera o status.

    Isso significa que se mudar qualquer uma dessas lógicas (pagamento, notificação, etc.), será preciso mexer na mesma classe.
    Ou seja, ela tem múltiplas responsabilidades.


     Open/Closed Principle  (Aberto para extensão, fechado para modificação)
     O código deve ser aberto para extensão, mas fechado para modificação.
## Violação:
     O método processar() precisa ser modificado toda vez que um novo tipo de pagamento for adicionado
     
     
 Dependency Inversion Principle (Inversão de Dependência)
 Dependa de abstrações, não de implementações concretas.

## Violação:
    O ProcessadorDePedidos depende diretamente de lógicas concretas de pagamento (cartão, boleto, etc.).
    Se quiser mudar a forma de pagamento, precisa editar a própria classe.


