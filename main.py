livros = []

# Função para cadastrar um livro
def cadastrar():
    titulo = input("Digite o título do livro: ")
    autor = input("Digite o autor do livro: ")
    ano = input("Digite o ano de publicação: ")
    ISBN = int(input("Digite o ISBN do livro: "))

    livro = {
        "isbn": ISBN,
        "titulo": titulo,
        "autor": autor,
        "ano": ano,
        "status": "disponível"
    }

    livros.append(livro)
    print("\nLivro cadastrado com sucesso!")

# Função para emprestar um livro
def emprestar_livro():
    isbn = int(input("Digite o ISBN do livro: "))
    for livro in livros:
        if livro["isbn"] == isbn:
            if livro["status"] == "disponível":
                livro["status"] = "emprestado"
                print("\nEmpréstimo realizado com sucesso!")
            else:
                print("\nLivro indisponível. Ele já está emprestado.")
            return
    print("\nLivro não encontrado.")

# Função para devolver um livro
def devolver_livro():
    isbn = int(input("Digite o ISBN do livro: "))
    for livro in livros:
        if livro["isbn"] == isbn:
            if livro["status"] == "emprestado":
                livro["status"] = "disponível"
                print("\nLivro devolvido com sucesso!")
            else:
                print("\nEsse livro já está disponível.")
            return
    print("\nLivro não encontrado.")

# Função para listar todos os livros
def listar_livros():
    if len(livros) == 0:
        print("\nNenhum livro cadastrado.")
        return
    print("\n===== LIVROS CADASTRADOS =====")
    for livro in livros:
        print("---------------------------")
        print("ISBN:", livro["isbn"])
        print("Título:", livro["titulo"])
        print("Autor:", livro["autor"])
        print("Ano:", livro["ano"])
        print("Status:", livro["status"])

# Função para buscar livro por título ou autor
def buscar():
    pesquisa = input("\nDigite o título ou autor do livro: ").lower()
    encontrado = False

    for livro in livros:
        if pesquisa in livro["titulo"].lower() or pesquisa in livro["autor"].lower():
            print("\nLivro encontrado:")
            print("---------------------------")
            print("ISBN:", livro["isbn"])
            print("Título:", livro["titulo"])
            print("Autor:", livro["autor"])
            print("Ano:", livro["ano"])
            print("Status:", livro["status"])
            encontrado = True

    if encontrado == False:
        print("\nNenhum livro encontrado.")

# Função para ordenar livros
def ordenar():
    print("\nOrdenar por:")
    print("1 - Título")
    print("2 - Autor")
    print("3 - Ano")
    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        livros.sort(key=lambda livro: livro["titulo"])

    elif opcao == 2:
        livros.sort(key=lambda livro: livro["autor"])

    elif opcao == 3:
        livros.sort(key=lambda livro: livro["ano"])

    else:
        print("Opção inválida.")
        return

    print("\nLivros ordenados com sucesso!")

    for livro in livros:
        print("---------------------------")
        print("ISBN:", livro["isbn"])
        print("Título:", livro["titulo"])
        print("Autor:", livro["autor"])
        print("Ano:", livro["ano"])
        print("Status:", livro["status"])
