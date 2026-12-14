
import json
import os

ARQUIVO = "livros.json"

# Carregar livros salvos
def carregar_livros():
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    return []

# Salvar livros
def salvar_livros(livros):
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(livros, arquivo, indent=4, ensure_ascii=False)


livros = carregar_livros()

while True:
    print("\n====== SISTEMA DE BIBLIOTECA ======")
    print("1 - Cadastrar Livro")
    print("2 - Listar Livros")
    print("3 - Buscar Livro")
    print("4 - Excluir Livro")
    print("5 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        print("\n=== Cadastro ===")

        titulo = input("Título: ").strip()
        autor = input("Autor: ").strip()

        while True:
            ano = input("Ano de publicação: ")

            if ano.isdigit():
                ano = int(ano)
                break
            else:
                print("Digite um ano válido!")

        livro = {
            "titulo": titulo,
            "autor": autor,
            "ano": ano
        }

        livros.append(livro)
        salvar_livros(livros)

        print("Livro cadastrado com sucesso!")

    elif opcao == "2":
        print("\n=== Lista de Livros ===")

        if not livros:
            print("Nenhum livro cadastrado.")
        else:
            for i, livro in enumerate(livros, start=1):
                print(f"\nLivro {i}")
                print(f"Título: {livro['titulo']}")
                print(f"Autor: {livro['autor']}")
                print(f"Ano: {livro['ano']}")

    elif opcao == "3":
        print("\n=== Buscar Livro ===")

        busca = input("Digite o título: ").strip()

        encontrado = False

        for livro in livros:
            if livro["titulo"].lower() == busca.lower():
                print("\nLivro encontrado!")
                print(f"Título: {livro['titulo']}")
                print(f"Autor: {livro['autor']}")
                print(f"Ano: {livro['ano']}")
                encontrado = True

        if not encontrado:
            print("Livro não encontrado.")

    elif opcao == "4":
        print("\n=== Excluir Livro ===")

        busca = input("Digite o título do livro: ").strip()

        encontrado = False

        for livro in livros:
            if livro["titulo"].lower() == busca.lower():
                livros.remove(livro)
                salvar_livros(livros)
                print("Livro removido com sucesso!")
                encontrado = True
                break

        if not encontrado:
            print("Livro não encontrado.")

    elif opcao == "5":
        print("Sistema encerrado.")
        break

    else:
        print("Opção inválida!")
