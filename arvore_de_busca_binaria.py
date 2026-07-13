class Node:
    def __init__(self, numero):
        self.numero = numero
        self.esquerda = None
        self.direita = None

    def inserir(raiz, numero):
        if raiz is None:
            return Node(numero)

        if numero < raiz.numero:
            raiz.esquerda = Node.inserir(raiz.esquerda, numero)
            return raiz    
        else:
            raiz.direita = Node.inserir(raiz.direita, numero)
            return raiz

    def percorrer_em_ordem(raiz):
        if raiz is not None:
            Node.percorrer_em_ordem(raiz.esquerda)
            print(raiz.numero, end=' ')
            Node.percorrer_em_ordem(raiz.direita)

    def buscar(raiz, numero):
        if raiz is None or raiz.numero == numero:
            return raiz

        if numero < raiz.numero:
            return Node.buscar(raiz.esquerda, numero)
        else:
            return Node.buscar(raiz.direita, numero)