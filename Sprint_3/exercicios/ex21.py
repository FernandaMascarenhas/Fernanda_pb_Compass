# Implemente duas classes, Pato e Pardal , que herdam de uma 
# superclasse chamada Passaro as habilidades de voar e emitir som.

class Passaro:
    def voar(self):
        print("Voando...")
    
    def emitir_som(self):
        pass

class Pato(Passaro):
    def emitir_som(self):
        print("Pato emitindo som...")
        print("Quack Quack")

class Pardal(Passaro):
    def emitir_som(self):
        print("Pardal emitindo som...")
        print("Piu Piu")

# Instanciando as classes e imprimindo os resultados
pato = Pato()
print("Pato")
pato.voar()
pato.emitir_som()

print("\nPardal")
pardal = Pardal()
pardal.voar()
pardal.emitir_som()
