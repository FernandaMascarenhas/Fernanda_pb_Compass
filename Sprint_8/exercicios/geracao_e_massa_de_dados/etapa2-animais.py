# Inicialize uma lista com 20 nomes de animais, ordene a lista em ordem alfabética 
# e exiba cada elemento. Depois, armazene o conteúdo em um arquivo CSV, com cada 
# nome em uma linha.

animais = ['Cachorro', 'Gato', 'Pássaro', 'Peixe', 'Cavalo', 'Hamster', 'Coelho', 'Tartaruga', 'Papagaio', 'Porquinho-da-Índia', 'Camaleão', 'Jabuti', 'Lhama', 'Arara', 'Ganso', 'Baleia', 'Golfinho', 'Lontra', 'Foca', 'Jacaré']
animais.sort()
for animal in animais:
    print(animal)

with open('animais.csv', 'w') as file:
    file.write('\n'.join(animais))


