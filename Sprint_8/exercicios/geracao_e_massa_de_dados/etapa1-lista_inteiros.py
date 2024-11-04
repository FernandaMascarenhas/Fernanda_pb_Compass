# Inicialize uma lista com 250 números inteiros aleatórios e aplique o método reverse() 
# para inverter a ordem dos elementos. Isso é útil para aprender sobre manipulação de 
# listas e uso de métodos específicos do Python.

import random

lista_inteiros = [random.randint(0, 1000) for _ in range(250)]
print(lista_inteiros)
print("-----------------------------------------")
lista_inteiros.reverse()
print(lista_inteiros)
