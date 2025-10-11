from livro import Livro
from bst import BST
from avl import AVL
from utils import carregar_livros_csv
from visualizacao import desenhar_arvore
from comparacao import comparar_bst_avl

def menu():
    bst = BST()
    avl = AVL()

    while True:
        print("\n===== Catálogo de Livros =====")
        print("1 - Inserir livro manualmente")
        print("2 - Carregar livros de arquivo")
        print("3 - Buscar livro por ID")
        print("4 - Remover livro")
        print("5 - Visualizar árvore BST (com percursos)")
        print("6 - Visualizar árvore AVL (com percursos)")
        print("7 - Comparar BST vs AVL")
        print("8 - Atualizar autor de um livro")
        print("0 - Sair")
        op = input("Escolha uma opção: ")

        if op == "1":
            try:
                id = int(input("ID: "))
                titulo = input("Título: ")
                autor = input("Autor: ")
            except ValueError:
                print("ID inválido.")
                continue

            # Verifica se já existe na BST (usar BST porque contém todos os livros atuais)
            existente = bst.buscar(bst.raiz, id)
            if existente:
                print("ID já existe no sistema:")
                print("  Atual ->", existente.livro)
                resp = input("Deseja sobrescrever os dados deste livro? (s/n): ").strip().lower()
                if resp not in ("s", "sim", "y", "yes"):
                    print("Inserção cancelada.")
                    continue
                # se aceitou sobrescrever, cria e adiciona (vai atualizar em BST e AVL)
            livro = Livro(id, titulo, autor)
            bst.adicionar(livro)
            avl.adicionar(livro)
            print("Livro inserido/atualizado com sucesso!")

        elif op == "2":
            nome = input("Nome do arquivo (ex: livros.csv): ")
            try:
                livros = carregar_livros_csv(nome)
                for l in livros:
                    bst.adicionar(l)
                    avl.adicionar(l)
                print("Livros carregados com sucesso!")
            except FileNotFoundError:
                print("Arquivo não encontrado.")

        elif op == "3":
            try:
                id = int(input("Digite o ID para buscar: "))
                no_bst = bst.buscar(bst.raiz, id)
                no_avl = avl.buscar(avl.raiz, id)
                print("[BST]", no_bst.livro if no_bst else "Não encontrado")
                print("[AVL]", no_avl.livro if no_avl else "Não encontrado")
            except ValueError:
                print("ID inválido.")

        elif op == "4":
            try:
                id = int(input("Digite o ID para remover: "))
                bst.deletar(id)
                avl.deletar(id)
                print("Removido em ambas as árvores.")
            except ValueError:
                print("ID inválido.")

        # --- Visualização da BST ---
        elif op == "5":
            if not bst.raiz:
                print("A árvore BST está vazia.")
                continue
            print("\n--- Visualizar BST ---")
            print("1 - Pré-Ordem\n2 - In-Ordem\n3 - Pós-Ordem\n4 - Em Largura")
            sub = input("Escolha: ")
            if sub == "1":
                ordem = bst.pre_ordem(bst.raiz)
            elif sub == "2":
                ordem = bst.in_ordem(bst.raiz)
            elif sub == "3":
                ordem = bst.pos_ordem(bst.raiz)
            elif sub == "4":
                ordem = bst.em_largura(bst.raiz)
            else:
                print("Opção inválida.")
                continue
            for livro in ordem:
                print(livro)
            print("\nGerando visualização gráfica da árvore BST...")
            desenhar_arvore(bst.raiz, ordem)

        # --- Visualização da AVL ---
        elif op == "6":
            if not avl.raiz:
                print("A árvore AVL está vazia.")
                continue
            print("\n--- Visualizar AVL ---")
            print("1 - Pré-Ordem\n2 - In-Ordem\n3 - Pós-Ordem\n4 - Em Largura")
            sub = input("Escolha: ")
            if sub == "1":
                ordem = avl.pre_ordem(avl.raiz)
            elif sub == "2":
                ordem = avl.in_ordem(avl.raiz)
            elif sub == "3":
                ordem = avl.pos_ordem(avl.raiz)
            elif sub == "4":
                ordem = avl.em_largura(avl.raiz)
            else:
                print("Opção inválida.")
                continue
            for livro in ordem:
                print(livro)
            print("\nGerando visualização gráfica da árvore AVL...")
            desenhar_arvore(avl.raiz, ordem)

        # --- Comparação BST vs AVL ---
        elif op == "7":
            print("\n=== Comparação BST vs AVL ===")
            comparar_bst_avl(bst, avl)
            
        elif op == "8":
            try:
                id = int(input("Digite o ID do livro a atualizar: "))
                no_bst = bst.buscar(bst.raiz, id)
                no_avl = avl.buscar(avl.raiz, id)

                if no_bst and no_avl:
                    print(f"Livro encontrado: {no_bst.livro}")

                    # Solicita o novo autor, garantindo que não seja vazio
                    while True:
                        novo_autor = input("Digite o novo autor: ")
                        if novo_autor.strip():  # Verifica se não é vazio
                            break
                        else:
                            print("O autor não pode ser vazio. Por favor, digite um autor válido.")

                    # Atualiza o autor em ambos
                    no_bst.livro.autor = novo_autor
                    no_avl.livro.autor = novo_autor
                    print("Autor atualizado com sucesso!")
                else:
                    print("Livro não encontrado nas árvores.")
            except ValueError:
                print("ID inválido.")


        elif op == "0":
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    menu()
