import textwrap

def menu():
    menu = '''\n
    =================== Menu ===================
    [d]\tDepositar
    [s]\tSacar
    [e]\tExtrato
    [nc]\tNova Conta
    [lc]\tListar Contas
    [nu]\tNovo usuário
    [q]\tSair
    =>'''

    return input(textwrap.dedent(menu))

def deposito(saldo, valor, extrato, /):
    if valor > 0:
        saldo += valor
        extrato += f'Deposito:\tR$ {valor:.2f}\n'
        print('\n Deposito realizado com sucesso.')
    else:
        print("\n !!! Erro !!! O valor informado é inválido.")

    return saldo, extrato

def saque(*, saldo, valor, extrato, limite_diario, registro_saque, limite_saque):
    excedeu_saldo = valor > saldo
    excedeu_limite = valor > limite_diario
    excedeu_saques = registro_saque >= limite_saque
    
    if excedeu_saldo:
        print("\n !!! Erro Operação !!! Você não tem saldo suficiente.")

    elif excedeu_limite:
        print("!!! Erro Operação !!! O valor do saque execede o limite.")
    
    elif excedeu_saques:
        print("\n !!! Erro Operação !!! Número máximo de saques excedido.")

    elif valor > 0:
        saldo -= valor
        extrato += f'Saque:\t\tR$ {valor:.2f}\n'
        registro_saque += 1
        print('\n Saque realizado com sucesso.')

    else:
        print("\n !!! Erro !!! O valor informado é inválido.")

    return saldo, extrato, registro_saque

def exibir_extrato(saldo, /, *, extrato):
    print("******************* Extrato *******************")
    print("Não foram realizadas movimentações." if not extrato else extrato)
    print(f"\nSaldo:\t\tR$ {saldo:.2f}")
    print("###############################################")

def criar_usuario(usuarios):
    cpf = input("Informe o CPF (somente número): ")
    usuario = filtrar_usuario(cpf, usuarios)

    if usuario:
        print("\n !!! Já existe usuário com esse CPF. !!! ")
        return
    
    else:
        nome = input("Informe o nome completo: ")
        data_nascimento = input("Informe uma data de nascimento (dd-mm-aaaa): ")
        endereco = input("Informe o endereço (logradouro, nro - bairro - cidade/sigla estado): ")

        usuarios.append({"nome": nome, "data_nascimento": data_nascimento, "cpf":cpf, "endereco":endereco})

        print("Usuario Criado com sucesso!")

def filtrar_usuario(cpf, usuarios):
    usuarios_filtrados=[usuario for usuario in usuarios if usuario["cpf"] == cpf]
    return usuarios_filtrados[0] if usuarios_filtrados else None

def criar_conta(agencia, numero_conta, usuarios):
    cpf = input("Informe o CPF do usuário: ")
    usuario = filtrar_usuario(cpf, usuarios)

    if usuario:
        print("\n==== Conta criada com sucesso! ===")
        return {"agencia": agencia, "numero_conta": numero_conta, "usuario":usuario}
    else:
        print("\n !!! Usuário não encontrado, fluxo de criação de conta encerrado. !!!")

def listar_contas(contas):
    for conta in contas:
        linha = f"""\
            Agência:\t{conta['agencia']}
            C/C:\t\t{conta ['numero_conta']}
            Titular:\t{conta['usuario']['nome']}
            """
        print("=" * 100)
        print(textwrap.dedent(linha))

def main():
    LIMITE_SAQUES = 3
    AGENCIA = "3263"
    
    saldo = 0
    limite_diario = 500
    registro_saque = 0
    extrato = ""
    usuarios = []
    contas = []

    while True:
        opcao = menu()
        
        if opcao == "d":
            valor = float(input("Informe o valor do deposito: "))
            saldo, extrato = deposito(saldo, valor, extrato)

        elif opcao == "s":

            valor = float(input("Informe o valor para saque: "))

            saldo, extrato, registro_saque = saque(
                saldo=saldo,
                valor=valor,
                extrato=extrato,
                limite_diario=limite_diario,
                registro_saque=registro_saque,
                limite_saque=LIMITE_SAQUES,
            )

        elif opcao == "e":
            exibir_extrato(saldo, extrato=extrato)
        
        elif opcao == "nu":
            criar_usuario(usuarios)        
        
        elif opcao =="nc":
            numero_conta = len (contas) + 1
            conta = criar_conta(AGENCIA, numero_conta, usuarios)

            if conta:
                contas.append(conta)
            
        elif opcao == "lc":
            listar_contas(contas)

        elif opcao == "q":
            break

        else:
            print(" !!! Operacao invalida !!!")
main()