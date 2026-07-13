import sys
from arvore_de_busca_binaria import Node

def numeros_aleatorios(n):
    import random
    return list(set(random.randint(1, 10000) for x in range(n)))

def numeros_ordenados(n):
    return list(range(1, n + 1))

def bst(conjunto):
    print("Inserindo conjunto  com árvore binária:")
    root = None
    for numero in conjunto:
        root = Node.inserir(root, numero)    

    for numero in conjunto:
        Node.percorrer_em_ordem(root)
    
    numero = int(input("Digite um número para buscar na árvore binária: "))
    resultado = Node.buscar(root, numero)

    if resultado:
        print(f"Número {numero} encontrado na árvore binária.")
    else:
        print(f"Número {numero} não encontrado na árvore binária.")



def main():
    sys.setrecursionlimit(5000)

    conjunto_a = numeros_aleatorios(1000)
    conjunto_b = numeros_ordenados(1000)

    bst(conjunto_a)
    bst(conjunto_b)
   

if __name__ == "__main__":
    main()

