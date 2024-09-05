def conta_vogais(texto:str)-> int:
    # Conjunto de vogais para comparação
    vogais = {'a', 'e', 'i', 'o', 'u'}
    
    # Filtra os caracteres que são vogais na string 
    vogais_filtradas = filter(lambda char: char.lower() in vogais, texto)
    
    # Conta o número de vogais utilizando len
    return len(list(vogais_filtradas))

print(conta_vogais("Exemplo de string")) 
