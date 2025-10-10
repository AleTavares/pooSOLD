# Análise das Violações SOLID e Refatoração

## 🔹 Single Responsibility Principle (SRP)
**Problema:**  
A classe `ProcessadorDePedidos` fazia tudo — processava pedidos, fazia pagamentos e enviava notificações.

**Correção:**  
Cada responsabilidade foi isolada:
- Classes específicas de pagamento (`PagamentoCartaoCredito`, `PagamentoBoleto`, `PagamentoPix`)
- Classes específicas de notificação (`NotificacaoEmail`, `NotificacaoSMS`)

---

## 🔹 Open/Closed Principle (OCP)
**Problema:**  
Era necessário alterar o código do `ProcessadorDePedidos` para adicionar novas formas de pagamento.

**Correção:**  
Agora o sistema está aberto para extensão e fechado para modificação — basta criar novas classes que implementem `IPagamento` ou `INotificacao`.

---

## 🔹 Liskov Substitution Principle (LSP)
**Problema:**  
Não havia herança estruturada, dificultando substituição segura.

**Correção:**  
Todas as classes de pagamento e notificação herdam de interfaces abstratas (`IPagamento` e `INotificacao`), podendo ser trocadas sem afetar o sistema.

---

## 🔹 Interface Segregation Principle (ISP)
**Problema:**  
Uma única classe lidava com funcionalidades distintas (pagamento e notificação).

**Correção:**  
As interfaces foram separadas — uma para pagamento e outra para notificação, mantendo o código mais coeso.

---

## 🔹 Dependency Inversion Principle (DIP)
**Problema:**  
A classe principal dependia de implementações concretas de pagamento e notificação.

**Correção:**  
Agora o `ProcessadorDePedidos` depende de **abstrações** (`IPagamento` e `INotificacao`), e não de implementações diretas.  
Isso permite injetar qualquer método de pagamento/notificação sem alterar o processador.

---

## ✅ Resultado Final
O código ficou modular, reutilizável e fácil de estender.  
Para adicionar um novo método (ex: Pix ou SMS), basta criar uma nova classe implementando as interfaces, sem modificar o código existente.
