# Sistema Bancário V2

Projeto do Curso Python da DIO

Neste projeto foi separado funções para cada operação presente na V1. Sendo elas:

* Depósito;
* Saque;
* Extrato.

Adicionado 3 novas funções:

* Criar Usuário;
* Criar Conta;
* Listar Contas.

---
## Regras de cada função
### Depósito
* Deve receber os argumentos apenas por posição (positional only);
* Todos os depósitos devem ser registrados em uma váriavel;
* O valor não pode ser negativo;
* Todas operações devem ser registradas em Extrato.

### Saque
* Deve receber os argumentos apenas por nome (keyword only);
* O Sistema permite três saques por dia;
* Limite de saque de R$ 500 por dia;
* Caso uma das opções acima apresentar erro, exibir mensagem;
* Caso não tenha saldo apresentar mensagem de saldo insuficiente;
* Todas as operações devem ser registradas em Extrato.

### Extrato
* Deve receber os argumentos por posição e nome (positional only e keywork only);
* Deve listar toas as operações;
* No final Mostrar o saldo atual da conta;
* Se não não tiver movimentações, exibir (*Não foram realizadas movimentações.*)

### Criar usuário
* O Programa deve armazenar os usuários em lista;
* Composição do usuário:
    * Nome;
    * Data de nascimento;
    * CPF;
    * Endereço: (Logradouro, nro, bairro, cidade/sigla estado);
* Não pode cadastrar 2 usuários com o mesmo CPF.

### Criar Conta
* O Programa deve armazenar contas em lista;
* Composição da conta:
    * Agência;
    * Número da conta;
    * Usuário.
* Número da conta é sequencial;
* Número da agência é fixo.
* Um usuário pode ter mais de uma conta, mas uma conta pertence somente a um usuário.

### Listar conta
* Exibir lista de contas;
* Composição da lista:
    * Agência;
    * Número da conta;
    * Nome do titular.



