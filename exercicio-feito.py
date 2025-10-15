# FALTAS DO SOLID QUE PERCEBI NO CÓDIGO:
#1. OCP (Open/Closed Principle): A classe ProcessadorDePedidos não está aberta para extensão.
# Se quisermos adicionar um novo método de pagamento, teríamos que modificar o método processar,
# violando o princípio OCP.
#2.SRP (Single Responsibility Principle): A classe ProcessadorDePedidos tem mais de uma responsabilidade e não pode.
#3 . ISP (Interface Segregation Principle): A classe ProcessadorDePedidos força os clientes a dependerem de métodos que eles não usam.
#4 . LSP (Liskov Substitution Principle): Se criarmos subclasses de ProcessadorDePedidos, elas podem não se comportar como a classe base.



#Código reformado:

class ProcessadorDePedidos():
    
     def __init__pedido(self, pedido):
        return "Pedido recebido!"
  

class MetodoPagamento(ProcessadorDePedidos):
    
  pass

class CartaoCredito(MetodoPagamento):
 
  pass

class BoletoBancario(MetodoPagamento):
    pass

class Notificaçao(ProcessadorDePedidos):
   pass

class Email(Notificaçao):
    pass





