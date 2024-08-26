# Escreva uma função que recebe uma lista e retorna uma nova lista 
# sem elementos duplicados. Utilize a lista a seguir para testar sua função.
# ['abc', 'abc', 'abc', '123', 'abc', '123', '123']

def remover_duplicados(lista):
    return list(set(lista))

# Testando a função
lista_teste = ['abc', 'abc', 'abc', '123', 'abc', '123', '123']
nova_lista = remover_duplicados(lista_teste)
print(nova_lista)
