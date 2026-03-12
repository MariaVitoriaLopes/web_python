from livro import Livro, LivroDigital
from usuario import Usuario
from biblioteca import Biblioteca

biblioteca = Biblioteca()

while True:
    print("\n--- SISTEMA DE BIBLIOTECA ---")
    print("1. Cadastrar Livro")
    print("2. Cadastrar Usuário")
    print("3. Realizar Empréstimo")
    print("4. Devolver Livro")
    print("5. Listar Disponíveis")
    print("6. Listar Emprestados")
    print("7. sair")

    op = input("Opção: ")

    if op == '1':
        titulo = input("Título: ")
        autor = input("Autor: ")
        ano = input("Ano: ")
        tipo = input("É digital? (s/n): ")
        if tipo.lower() == 's':
            tam = input("Tamanho (MB): ")
            biblioteca.adicionar_livro(LivroDigital(titulo, autor, ano, tam))
        else:
            biblioteca.adicionar_livro(Livro(titulo, autor, ano))

    elif op == '2':
        n = input("Nome: ")
        m = input("Matrícula: ")
        biblioteca.cadastrar_usuario(Usuario(n, m))

    elif op == '3':
        mat = input("Matrícula do usuário: ")
        tit = input("Título do livro: ")
        
        user = next((u for u in biblioteca.lista_usuarios if u.matricula == mat), None)
        book = next((l for l in biblioteca.lista_livros if l.titulo == tit), None)

        if user and book:
            if user.pegar_emprestado(book):
                print("Empréstimo realizado!")
            else:
                print("Livro já está ocupado.")
        else:
            print("Usuário ou Livro não encontrado.")

    elif op == '4':
        mat = input("Matrícula: ")
        tit = input("Título do livro: ")
        user = next((u for u in biblioteca.lista_usuarios if u.matricula == mat), None)
        book = next((l for l in biblioteca.lista_livros if l.titulo == tit), None)
        
        if user and book:
            if user.devolver_livro(book):
                print("Devolução ok!")
            else:
                print("Este livro não estava com este usuário.")

    elif op == '5':
        biblioteca.listar_livros_disponiveis()


    elif op == '6':
        print("\n--- LIVROS EMPRESTADOS ---")
        biblioteca.listar_livros_emprestados()


    elif op == '7':
        break