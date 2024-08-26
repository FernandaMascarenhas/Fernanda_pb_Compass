# Escreva uma função que recebe um número variável de parâmetros não nomeados 
# e um número variado de parâmetros nomeados e imprime o valor de cada parâmetro recebido.
# Teste sua função com os seguintes parâmetros: (1, 3, 4, 'hello', parametro_nomeado='alguma coisa', x=20)

def imprime_parametros(*args, **kwargs):
    # Lista para armazenar todos os valores
    valores = []

    # Adiciona os valores dos parâmetros não nomeados
    for valor in args:
        valores.append(str(valor))

    # Adiciona os valores dos parâmetros nomeados
    for valor in kwargs.values():
        valores.append(str(valor))

    # Junta todos os valores com '\n' e imprime o resultado
    resultado = '\n'.join(valores)
    print(resultado)
    return resultado

# Testando a função
saida = imprime_parametros(1, 3, 4, 'hello', parametro_nomeado='alguma coisa', x=20)

