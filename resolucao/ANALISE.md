# Análise: Violações e Refatoração com SOLID

## 1) Violações no código original

1. **SRP (Single Responsibility Principle)**  
   A classe `ProcessadorDePedidos` fazia *tudo*: processar pedido, decidir e executar o pagamento, e notificar o cliente. Muitas razões para mudar (pagamento, notificação, regras do pedido) concentradas em um único lugar.

2. **OCP (Open/Closed Principle)**  
   Para adicionar um novo pagamento (ex.: Pix) ou notificação (ex.: SMS), era necessário **alterar** `ProcessadorDePedidos` (mais `if/elif`). O código **não** estava aberto para extensão e fechado para modificação.

3. **DIP (Dependency Inversion Principle)**  
   `ProcessadorDePedidos` dependia de **detalhes concretos** (condicionais de `tipo_pagamento` e notificação fixa por e-mail), em vez de depender de **abstrações**. Isso acopla a orquestração aos detalhes.

4. **ISP (Interface Segregation Principle)**  
   Embora não houvesse interfaces formais, o desenho forçava o “cliente” (o processador) a conhecer detalhes de pagamento e notificação, misturando responsabilidades. Ao introduzirmos interfaces coesas (Pagamento/Notificador), reduzimos dependências desnecessárias.

5. **LSP (Liskov Substitution Principle)**  
   O código original não usava herança/abstrações. Porém, a forma de expansão via `if/elif` desincentiva substituição segura. Na refatoração, garantimos que qualquer `MetodoPagamento`/`Notificador` possa substituir sua abstração sem quebrar o fluxo.

---

## 2) Refatoração proposta

### a) Abstrações focadas (ISP + DIP)
- Criadas interfaces (`abstract base classes`) **`MetodoPagamento`** e **`Notificador`**.
- O **`ProcessadorDePedidos`** recebe essas dependências por **injeção** (construtor).  
  ➜ **DIP**: depende de **abstrações**, não de implementações.

### b) Estratégias (Strategy) para pagamento e notificação (SRP + OCP + LSP)
- Implementações concretas:
  - `PagamentoCartaoCredito`, `PagamentoBoleto` e **(BÔNUS)** `PagamentoPix`.
  - `NotificadorEmail` e **(BÔNUS)** `NotificadorSMS`.
- O processador só chama `pagar()` e `notificar()`.  
  ➜ **SRP**: processador só orquestra.  
  ➜ **OCP**: adicionar um novo método = criar nova classe; não altera o processador.  
  ➜ **LSP**: qualquer implementação substitui a abstração de forma transparente.

### c) Registro/plug-in (OCP prático)
- Decoradores `@registrar_pagamento("nome")` e `@registrar_notificador("nome")` criam um **registro**.  
- `criar_pagamento("pix")`/`criar_notificador("sms")` instanciam sem `if/elif`.  
  ➜ Para novas formas, basta **uma nova classe** com o decorator. Nada muda no processador.

### d) Entidade de domínio clara
- `Pedido` como `@dataclass`, isolando dados do pedido (SRP e legibilidade).

---

## 3) Como as mudanças resolvem os problemas

- **Menos acoplamento (DIP)**: o processador ignora detalhes de gateways de pagamento e canais de notificação.
- **Extensibilidade real (OCP)**: novas estratégias entram por novas classes/plugs; não se toca no núcleo.
- **Legibilidade e manutenção (SRP)**: cada classe faz uma coisa bem definida.
- **Substituibilidade (LSP)**: troca-se a implementação sem alterar o cliente.
- **Interfaces pequenas (ISP)**: apenas os métodos necessários (pagar/notificar).

---

## 4) Bônus aplicado

- **Novo pagamento: Pix** → `PagamentoPix` + `@registrar_pagamento("pix")`.
- **Novo canal: SMS** → `NotificadorSMS` + `@registrar_notificador("sms")`.

Ambos funcionam **sem** editar `ProcessadorDePedidos`, provando OCP/DIP.

---

## 5) Como rodar

```bash
python resolucao/sistema_refatorado.py
