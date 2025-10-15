

# Sistema de Acesso à Sala de Reuniões

SENHA_CORRETA = "techwork1"

def solicitar_codigo_acesso():
    while True:
        senha = input("Digite o código de acesso à sala: ")
        if senha == SENHA_CORRETA:
            nome = input("Acesso liberado. Bem-vindo! Por favor, informe seu nome: ")
            print(f"Acesso liberado, bem-vindo {nome} à sala de reuniões.\n")
            return nome
        else:
            print("Código inválido, tente novamente.\n")

def menu_principal(nome_usuario):
    while True:
        print("\n--- MENU PRINCIPAL ---")
        print("1 - Permanecer na sala")
        print("2 - Sair da sala")
        print("3 - Encerrar o sistema")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            submenu_permanecer()
        elif opcao == "2":
            print(f"\n{nome_usuario}, saiu da sala. Deseja fazer outra operação?\n")
        elif opcao == "3":
            print(f"\nSistema finalizado. Até logo, {nome_usuario}!")
            break
        else:
            print("Opção inválida. Tente novamente.")

def submenu_permanecer():
    while True:
        print("\n--- SUBMENU: Permanecer na sala ---")
        print("1 - Acender a luz da sala")
        print("2 - Apagar a luz da sala")
        print("3 - Voltar ao menu principal")

        sub_opcao = input("Escolha uma opção: ")

        if sub_opcao == "1":
            print("A luz da sala está acesa.")
        elif sub_opcao == "2":
            print("A luz da sala está apagada.")
        elif sub_opcao == "3":
            break
        else:
            print("Opção inválida. Tente novamente.")

