# sistema refatorado 

# A classe ProcessadorDePedidos faz várias coisas ao mesmo tempo: 
# Processa pedidos, trata pagamentos e envia notificações. Isso fere o princípio da responsabilidade única.

# criei uma interface Pagamento e duas classes que implementam essa interface: PagamentoBoleto e PagamentoPix...

# Usamos a interface Pagamento para definir o método pagar, que é implementado de maneira diferente em cada classe.

# A classe ProcessarPedido é responsável apenas por processar pedidos, seguindo o princípio da responsabilidade única.

# Assim, cada classe tem uma única responsabilidade, tornando o código mais modular e fácil de manter.

# E Não violando o princípio da SOLID.