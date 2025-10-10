import matplotlib.pyplot as plt
import networkx as nx

def desenhar_arvore(raiz, ordem=None):
    if raiz is None:
        print("Árvore vazia.")
        return

    G = nx.DiGraph()
    pos = {}

    # Função recursiva para construir o grafo e definir posições
    def construir_grafo(no, x=0, y=0, dx=1):
        if no is None:
            return
        G.add_node(no.livro.id, label=f"{no.livro.id}\n{no.livro.titulo}")
        pos[no.livro.id] = (x, y)
        if no.esq:
            G.add_edge(no.livro.id, no.esq.livro.id)
            construir_grafo(no.esq, x - dx, y - 1, dx / 1.8)
        if no.dir:
            G.add_edge(no.livro.id, no.dir.livro.id)
            construir_grafo(no.dir, x + dx, y - 1, dx / 1.8)

    # Monta o grafo
    construir_grafo(raiz)

    # Define cores de acordo com o percurso (opcional)
    node_colors = []
    if ordem:
        ordem_ids = [livro.id for livro in ordem]
        for node in G.nodes:
            if node in ordem_ids:
                idx = ordem_ids.index(node)
                color = (1, 1 - idx / len(ordem_ids), 1 - idx / len(ordem_ids))
            else:
                color = (0.8, 0.8, 0.8)
            node_colors.append(color)
    else:
        node_colors = "lightblue"

    labels = nx.get_node_attributes(G, "label")

    # Desenha a árvore
    plt.figure(figsize=(10, 6))
    nx.draw(
        G,
        pos,
        with_labels=True,
        labels=labels,
        node_color=node_colors,
        node_size=1800,
        font_size=9,
        font_weight="bold",
        arrows=True,
        connectionstyle="arc3,rad=0.0"
    )
    plt.title("Visualização da Árvore BST (Layout Binário Verdadeiro)")
    plt.axis("off")
    plt.show()
