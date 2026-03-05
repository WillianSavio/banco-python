
from  funcoes import*

print(" === BEM VINDO AO BANCO WJS 💸🪙💳 === ")


while True:

    conta_usuario = cadastro_usuario()

    if conta_usuario != "cpf-invalido":
        print(" Usuário cadastrado com sucesso! \n")

    while True:

        menu_opcoes()
        
        opcao_escolhida = input(" Qual opção você deseja? ")

        match opcao_escolhida:
            case "1": depositar(conta_usuario)
                
            case "2": sacar(conta_usuario)
                
            case "3": verificar_saldo(conta_usuario)
                
            case "4": extrato(conta_usuario)
                
            case "5":
                print(" Encerrando o sistema... ")
                break
    break


