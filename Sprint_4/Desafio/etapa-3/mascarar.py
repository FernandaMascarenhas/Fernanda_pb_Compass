import hashlib

def mascarar_dados():
    while True:
        # Receber a string via input
        texto = input("Digite um texto para mascaramento (ou 'sair' para encerrar): ")
        
        # Permitir sair do loop
        if texto.lower() == 'sair':
            print("Encerrando...")
            break
        
        # Gerar o hash SHA-1
        hash_sha1 = hashlib.sha1(texto.encode())
        
        # Imprimir o hash gerado
        print(f"Hash SHA-1: {hash_sha1.hexdigest()}\n")

if __name__ == "__main__":
    mascarar_dados()
