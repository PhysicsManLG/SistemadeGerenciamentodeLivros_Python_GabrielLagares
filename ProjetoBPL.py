"""
BIBLIOTECA PESSOAL DO LAGARES 1.0
---------------------------------
Sistema de gerenciamento de livros feito em Python com base em Programação Orientada a Objetos (POO).
Permite cadastrar, listar, buscar, editar e remover livros da biblioteca pessoal do usuário.

Objetivos:
- Praticar encapsulamento e manipulação de objetos.
- Aplicar boas práticas de estruturação de código (organização em classes, validações, e menu interativo).
"""

# Classe que representa a estrutura básica de um livro.
# Cada instância de Livro guarda informações específicas.
class Livro:
    def __init__(
        self,
        titulo="",
        autor="",
        ano="",
        genero="",
        nacionalidade="",
        status="Não Lido",
    ):
        # Atributos fundamentais de cada livro
        self.titulo = titulo
        self.autor = autor
        self.ano = ano
        self.genero = genero
        self.nacionalidade = nacionalidade
        self.status = status

    def marcar_lido(self):
        # Marca o livro como lido, se ainda não estiver.
        if self.status != "Lido":
            self.status = "Lido"
            print("Agora o livro foi lido!")
        else:
            print("este livro já foi lido")

    def marcar_nao_lido(self):
        # Marca o livro como não lido.
        if self.status != "Não Lido":
            self.status = "Não Lido"
            print("O livro não foi lido!")
        else:
            print("O livro ainda não foi lido!")

    def detalhes(self):
        # Retorna um dicionário com todas as informações do livro.
        return {
            "Título": self.titulo,
            "Autor": self.autor,
            "Ano de Publicação": self.ano,
            "Gênero": self.genero,
            "Nacionalidade": self.nacionalidade,
            "Status": self.status,
        }


# Classe que gerencia o conjunto de livros e as operações sobre eles.
class Biblioteca:
    def __init__(self):
        # Atributo que armazena todos os livros cadastrados
        self.livros = []

    def coletar_dados_livros(self):
        '''
        Coleta os dados necessários para criar um novo livro.
        Garante que todos os campos obrigatórios sejam preenchidos
        e que o ano seja numérico.
        '''
        
        titulo = ""
        while titulo.strip() == "":
            titulo = input("Nome do Livro: ")
            if titulo.strip() == "":
                print("O campo título não pode ficar vazio. Tente novamente!")

        autor = ""
        while autor.strip() == "":
            autor = input("Nome do autor (exatamente da forma que está no livro): ")
            if autor.strip() == "":
                print("O campo autor não pode ficar vazio. Tente novamente!")

        ano = None
        while ano is None:
            ano_int = input("Informe o ano de publicação do livro: ").strip()
            try:
                ano = int(ano_int)
            except ValueError:
                print("Ano inválido, somente valor numérico. Tente novamente")

        genero = ""
        while genero.strip() == "":
            genero = input("Informe o gênero do livro: ")
            if genero.strip() == "":
                print("O campo gênero não pode ficar vazio. Tente novamente!")

        nacionalidade = ""
        while nacionalidade.strip() == "":
            nacionalidade = input("Informe a nacionalidade do livro: ")
            if nacionalidade.strip() == "":
                print("O campo nacionalidade não pode ficar vazio. Tente novamente")

        livro = Livro(titulo, autor, ano, genero, nacionalidade)
        return livro

    def adicionar_livro(self, livro):
        '''
        Adiciona um novo livro à biblioteca, verificando duplicatas
        e exibindo a lista atualizada ao final.
        '''

        if not isinstance(livro, Livro):
            raise ValueError(
                f"O objeto não é um livro válido. Esperando objeto do tipo Livro, mas recebi{type(livro).__name__}"
            )

        duplicado = False

        for livro_cadastrado in self.livros:
            if (
                livro_cadastrado.titulo.lower() == livro.titulo.lower()
                and livro_cadastrado.autor.lower() == livro.autor.lower()
            ):
                duplicado = True
                break

        if duplicado:
            print(
                f'\nAviso: O livro "{livro.titulo.title()}" de {livro.autor.title()} já tem cadastro, mas será adicionado mesmo assim!'
            )

        self.livros.append(livro)
        print(f'\nO livro "{livro.titulo.title()}" foi adicionado à biblioteca!\n')
        self.listar_livros()

    def buscar_livro(self) -> Livro | None:
        '''
        Busca um livro pelo título (ignora diferença de maiúsculas/minúsculas).
        Retorna o objeto Livro se encontrado, senão retorna None.
        '''

        print("")
        titulo_busca = input("informe o titulo do livro que procura: ").strip()

        for livro in self.livros:
            if livro.titulo.lower() == titulo_busca.lower():
                print(f'Livro "{livro.titulo.title()}" encontrado!')
                return livro
        print("\nLivro não encontrado!\n")
        return None

    def editar_livro(self):
        '''
        Permite editar os dados de um livro existente.
        Mostra os valores atuais e oferece opção de mantê-los (pressionando ENTER).
        '''

        livro = self.buscar_livro()
        if livro is None:
            return

        print("\nDados atuais do livro: ")
        for chave, valor in livro.detalhes().items():
            print(f"{chave}: {valor}")

        print(
            "\nDigite o novo valor para cada campo e pressione ENTER para manter o valor atual.\n"
        )

        novo_titulo = input(f"Título [{livro.titulo}]: ").strip()
        if novo_titulo:
            livro.titulo = novo_titulo

        novo_autor = input(f"Autor [{livro.autor}]: ").strip()
        if novo_autor:
            livro.autor = novo_autor

        while True:
            novo_ano_int = input(novo_ano_int)
            if not novo_ano_int:
                break
            try:
                novo_ano = int(novo_ano_int)
                livro.ano = novo_ano
                break
            except ValueError:
                print(
                    "Ano inválido. Digite apenas números (ou ENTER par manter o valor atual)."
                )

        novo_genero = input(f"Gênero [{livro.genero}]: ").strip()
        if novo_genero:
            livro.genero = novo_genero

        nova_nacionalidade = input(f"Nacionalidade [{livro.nacionalidade}]: ").strip()
        if nova_nacionalidade:
            livro.nacionalidade = nova_nacionalidade

        print(f"Status atual -> {livro.status}")
        novo_status = input(
            "Novo status [ Lido / Não Lido ] (pressione ENTER para manter): "
        ).strip()
        if novo_status:
            s = novo_status.lower()
            if s in ("lido", "l"):
                livro.status = "Lido"
            elif s in ("não lido", "nao lido", "n", "não", "nao"):
                livro.status = "Não Lido"
            else:
                print("Status não reconhecido - mantendo o valor atual.")

        print("\nLivro atualizado com sucesso. Novos dados: ")
        for chave, valor in livro.detalhes().items():
            print(f"{chave}: {valor}")

        self.listar_livros()

    def remover_livro(self):
        '''
        Remove um livro da biblioteca após confirmação.
        Exibe mensagem de sucesso e mostra lista atualizada.
        '''

        livro = self.buscar_livro()
        if livro is None:
            return

        print("\nLivro encontrado: ")
        for chave, valor in livro.detalhes().items():
            print(f"{chave}: {valor}")

        confirmacao = (
            input("\nTem certeza que deseja remover este livro? (S/N): ")
            .strip()
            .lower()
        )
        if confirmacao == "s":
            self.livros.remove(livro)
            print(f'\nO livro "{livro.titulo}" foi removido da biblioteca com sucesso!')
        else:
            print("\nRemoção Cancelada.")

        self.listar_livros()

    def listar_livros(self):
        '''
        Exibe os livros em formato de tabela, com colunas fixas e largura ajustada.
        Mostra os livros na ordem em que foram adicionados.
        '''

        largura_titulo = 30
        largura_autor = 20
        largura_ano = 8
        largura_genero = 25
        largura_nacionalidade = 15
        largura_status = 10

        print("")
        print("Título".ljust(largura_titulo), end="|")
        print("Autor".ljust(largura_autor), end="|")
        print("Ano".ljust(largura_ano), end="|")
        print("Gênero".ljust(largura_genero), end="|")
        print("Nacionalidade".ljust(largura_nacionalidade), end="|")
        print("Status".ljust(largura_status), end="|")
        print("")

        total_largura = (
            largura_titulo
            + largura_autor
            + largura_ano
            + largura_genero
            + largura_nacionalidade
            + largura_status
            + 5
        )
        print("-" * total_largura)

        for livro in self.livros:
            titulo = (
                (livro.titulo[:27] + "...") if len(livro.titulo) > 30 else livro.titulo
            )
            print(titulo.title().ljust(largura_titulo), end="|")
            print(livro.autor.title().ljust(largura_autor), end="|")
            print(str(livro.ano).ljust(largura_ano), end="|")
            print(livro.genero.title().ljust(largura_genero), end="|")
            print(livro.nacionalidade.title().ljust(largura_nacionalidade), end="|")
            print(livro.status.capitalize().ljust(largura_status))

        print("")


def exibir_menu():
    '''
    Mostra o menu principal do sistema.
    Cada número corresponde a uma funcionalidade da classe Biblioteca.
    '''
    print(
        """
==============================
     BIBLIOTECA DO LAGARES
==============================
1. Adicionar livro
2. Listar livros
3. Buscar livro
4. Editar livro
5. Remover livro
6. Sair
==============================
"""
    )

if __name__ == "__main__":
    # Cria a instância principal da biblioteca
    minha_biblioteca = Biblioteca()
    
    # Loop principal: mantém o programa rodando até o usuário sair
    while True:
        exibir_menu()
        opcao = input("Escolha a opção: ").strip()

        if opcao == "1":
            livro = minha_biblioteca.coletar_dados_livros()
            minha_biblioteca.adicionar_livro(livro)
        elif opcao == "2":
            minha_biblioteca.listar_livros()
            input("\nPressione ENTER para retornar ao menu")
        elif opcao == "3":
            minha_biblioteca.buscar_livro()
            input("\nPressione ENTER para retornar ao menu")
        elif opcao == "4":
            minha_biblioteca.editar_livro()
            input("\nPressione ENTER para retornar ao menu")
        elif opcao == "5":
            minha_biblioteca.remover_livro()
            input("\nPressione ENTER para retornar ao menu")
        elif opcao == "6":
            print("\nEncerrando!\n")
            break
        else:
            print("\nOpção inválida. Tente novamente.\n")