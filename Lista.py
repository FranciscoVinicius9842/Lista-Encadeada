lista = None

quantidade = int(input("Quantos números você quer adicionar? "))

for i in range(quantidade):
    numero = int(input("Digite um número: "))
    # Insere o número no início da lista
    lista = (numero, lista)

print("Lista encadeada:")
atual = lista
while atual is not None:
    print(atual[0])
    atual = atual[1]