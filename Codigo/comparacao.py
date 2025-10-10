import time
import matplotlib.pyplot as plt

def comparar_bst_avl(bst, avl):
    """Compara desempenho entre as árvores BST e AVL já carregadas no sistema."""

    if bst.raiz is None or avl.raiz is None:
        print("⚠️ As árvores estão vazias. Adicione livros antes de comparar.")
        return

    # Extrai todos os livros existentes da árvore BST (in-ordem garante mesma ordem)
    livros = bst.in_ordem(bst.raiz)

    # --- Teste de Inserção ---
    # Recria duas novas árvores temporárias para comparar tempos de inserção
    from bst import BST
    from avl import AVL
    bst_teste = BST()
    avl_teste = AVL()

    # Usa perf_counter() para medir tempos com alta precisão
    inicio_bst = time.perf_counter()
    for l in livros:
        bst_teste.adicionar(l)
    tempo_bst = (time.perf_counter() - inicio_bst) * 1000  # em milissegundos

    inicio_avl = time.perf_counter()
    for l in livros:
        avl_teste.adicionar(l)
    tempo_avl = (time.perf_counter() - inicio_avl) * 1000  # em milissegundos

    # --- Teste de Busca ---
    if len(livros) >= 3:
        chaves_busca = [livros[0].id, livros[len(livros)//2].id, livros[-1].id]
    else:
        chaves_busca = [livros[i].id for i in range(len(livros))]

    inicio_bst_busca = time.perf_counter()
    for chave in chaves_busca:
        bst_teste.buscar(bst_teste.raiz, chave)
    tempo_bst_busca = (time.perf_counter() - inicio_bst_busca) * 1000

    inicio_avl_busca = time.perf_counter()
    for chave in chaves_busca:
        avl_teste.buscar(avl_teste.raiz, chave)
    tempo_avl_busca = (time.perf_counter() - inicio_avl_busca) * 1000

    # --- Resultados no terminal ---
    print("\n=== Comparação de Desempenho (Dados Atuais) ===")
    print(f"Total de livros comparados: {len(livros)}")
    print(f"\n📘 Inserção:")
    print(f"BST -> {tempo_bst:.6f} ms, Comparações: {bst_teste.comparacoes}")
    print(f"AVL -> {tempo_avl:.6f} ms, Comparações: {avl_teste.comparacoes}, Rotações: {avl_teste.rotacoes}")

    print(f"\n🔍 Busca:")
    print(f"BST -> {tempo_bst_busca:.6f} ms")
    print(f"AVL -> {tempo_avl_busca:.6f} ms")

    # --- Gráfico comparativo (extra visual) ---
    plt.figure(figsize=(8, 5))
    categorias = ['Inserção (ms)', 'Busca (ms)']
    bst_valores = [tempo_bst, tempo_bst_busca]
    avl_valores = [tempo_avl, tempo_avl_busca]

    x = range(len(categorias))
    plt.bar([i - 0.2 for i in x], bst_valores, width=0.4, label='BST', color='lightblue')
    plt.bar([i + 0.2 for i in x], avl_valores, width=0.4, label='AVL', color='salmon')
    plt.xticks(x, categorias)
    plt.ylabel("Tempo (ms)")
    plt.title("Comparação de Desempenho: BST vs AVL (dados atuais)")
    plt.legend()
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.show()
