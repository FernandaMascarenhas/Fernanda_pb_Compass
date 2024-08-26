# Calcule o valor mínimo, valor máximo, valor médio e a mediana da lista gerada na célula abaixo:
# Obs.: Lembrem-se, para calcular a mediana a lista deve estar ordenada!

import random

random_list = random.sample(range(500), 50)

# Calculando o valor mínimo e máximo
valor_minimo = min(random_list)
valor_maximo = max(random_list)

# Calculando a média
media = sum(random_list) / len(random_list)

# Calculando a mediana
random_list.sort()  # Ordenando a lista para calcular a mediana
n = len(random_list)
if n % 2 == 0:
    mediana = (random_list[n//2 - 1] + random_list[n//2]) / 2
else:
    mediana = random_list[n//2]

# Imprimindo os resultados
print(f"Media: {media}, Mediana: {mediana}, Mínimo: {valor_minimo}, Máximo: {valor_maximo}")
