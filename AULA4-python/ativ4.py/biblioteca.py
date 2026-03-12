class Biblioteca:
    def __init__(self):
        self.lista_livros = []
        self.lista_usuarios = []

    def adicionar_livro(self, livro):
        self.lista_livros.append(livro)

    def cadastrar_usuario(self, usuario):
        self.lista_usuarios.append(usuario)

    def listar_livros_disponiveis(self):
        for l in self.lista_livros:
            if l.disponivel:
                print(l)

    def listar_livros_emprestados(self):
        encontrou = False
        for l in self.lista_livros:
            if not l.disponivel:
                print(l)
                encontrou = True
        if not encontrou:
            print("Nenhum livro emprestado no momento.")