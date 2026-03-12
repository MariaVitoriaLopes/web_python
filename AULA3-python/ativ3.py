agenda = {}

while True:
    print("\n--- AGENDA TELEFÔNICA ---")
    print("1. Cadastrar/Atualizar")
    print("2. Buscar")
    print("3. Excluir")
    print("4. Listar Todos")
    print("5. Sair")
    
    opcao = input("Escolha uma opção: ")

    if opcao == '1':
        nome = input("Digite o nome: ")
        telefone = input("Digite o telefone: ")
        agenda[nome] = telefone
        print("Contato salvo com sucesso!")

    elif opcao == '2':
        nome = input("Digite o nome para buscar: ")
        if nome in agenda:
            print(f"Telefone de {nome}: {agenda[nome]}")
        else:
            print("Contato não encontrado.")

    elif opcao == '3':
        nome = input("Digite o nome para excluir: ")
        if nome in agenda:
            del agenda[nome]
            print("Contato removido!")
        else:
            print("Contato não existe na agenda.")

    elif opcao == '4':
        if not agenda:
            print("A agenda está vazia.")
        else:
            print("\n--- LISTA DE CONTATOS ---")
            for nome, telefone in agenda.items():
                print(f"Nome: {nome} | Telefone: {telefone}")

    elif opcao == '5':
        print("Encerrando o programa...")
        break

    else:
        print("Opção inválida, tente novamente.")