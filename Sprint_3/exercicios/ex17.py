# Escreva uma função que recebe como parâmetro uma lista e retorna 3 listas: a lista 
# recebida dividida em 3 partes iguais. Teste sua implementação com a lista abaixo

def divide_lista_em_tres(lista: list) -> tuple:
    tamanho = len(lista) // 3
    return lista[:tamanho], lista[tamanho:2*tamanho], lista[2*tamanho:]

lista = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]

parte1, parte2, parte3 = divide_lista_em_tres(lista)

print(parte1, parte2, parte3)
