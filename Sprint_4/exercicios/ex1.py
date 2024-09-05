# Abre o arquivo e leia os números
with open('number.txt', 'r') as f:
    numeros = f.readlines()

# Converte os números para inteiros usando map
numeros_inteiros = list(map(int, numeros))

# Filtra apenas os números pares
pares = list(filter(lambda x: x % 2 == 0, numeros_inteiros))

# Ordena os números pares em ordem decrescente e pegue os 5 maiores
top_5_pares = sorted(pares, reverse=True)[:5]

# Calcula a soma dos 5 maiores números pares
soma_top_5 = sum(top_5_pares)

# Exibe os resultados
print(top_5_pares)
print(soma_top_5)
