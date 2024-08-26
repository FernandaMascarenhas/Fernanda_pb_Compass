# Implemente a classe Lampada. A classe Lâmpada recebe um booleano no seu 
# construtor, Truese a lâmpada estiver ligada, False caso esteja desligada. 
# A classe Lampada possuí os seguintes métodos:
# liga(): muda o estado da lâmpada para ligada
# desliga(): muda o estado da lâmpada para desligada
# esta_ligada(): retorna verdadeiro se a lâmpada estiver ligada, falso caso contrário

class Lampada:
    def __init__(self, estado_inicial: bool):
        self.ligada = estado_inicial

    def liga(self):
        self._ligada = True

    def desliga(self):
        self._ligada = False

    def esta_ligada(self) -> bool:
        return self._ligada

# Testando a classe Lampada

# Criando uma lâmpada desligada
lampada = Lampada(False)

# Ligando a lâmpada
lampada.liga()
print("A lâmpada está ligada?", lampada.esta_ligada())

# Desligando a lâmpada
lampada.desliga()
print("A lâmpada ainda está ligada?", lampada.esta_ligada())
