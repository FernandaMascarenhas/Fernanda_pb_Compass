# Relatório da Etapa III

## Descrição
O objetivo desta etapa foi desenvolver um script Python chamado `mascarar.py` para mascarar dados usando a função de hash SHA-1. O script foi configurado para rodar dentro de um container Docker, utilizando um arquivo `Dockerfile` que constrói a imagem e executa o código. O programa solicita ao usuário que insira um texto e, em seguida, gera o hash correspondente até que o comando "sair" seja fornecido.

## Passos Realizados

### 1. Criação do Arquivo `mascarar.py`
Foi implementado um script em Python que utiliza a biblioteca `hashlib` para gerar o hash SHA-1 a partir de uma string fornecida pelo usuário. O código funciona em um loop contínuo, solicitando entradas até que o comando "sair" seja digitado. Para cada entrada de texto, o hash SHA-1 correspondente é gerado e exibido no terminal.

- O script utiliza `input()` para receber a string.
- A função `hashlib.sha1()` transforma a string em um hash, e o método `.hexdigest()` exibe o hash gerado em formato hexadecimal.
- Um comando `if` foi utilizado para encerrar o loop quando o usuário digitar "sair".

### 2. Criação do Dockerfile
Foi criado um `Dockerfile` que define o ambiente necessário para executar o script `mascarar.py`. O Dockerfile realiza as seguintes operações:

- Usa a imagem base do Python 3.10 para garantir que a versão correta do interpretador esteja disponível no container.
- Define o diretório de trabalho como `/app` dentro do container, onde o script será copiado.
- Copia o arquivo `mascarar.py` para o diretório de trabalho no container.
- Configura o comando padrão do container para executar o script Python `mascarar.py` ao iniciar.

### 3. Construção e Execução da Imagem Docker
Com o `Dockerfile` configurado, foi utilizado o comando `docker build` para criar uma imagem Docker chamada `mascarar-image`. O comando utilizado foi:

```bash
docker build -t mascarar-image .
```

Após a construção bem-sucedida da imagem, o container foi iniciado com o comando:

```bash
sudo docker run mascarar-image
```

Esse comando executou o script `mascarar.py` dentro do container, permitindo que o usuário fornecesse textos para mascaramento e recebesse os hashes SHA-1 gerados.

### 4. Execução do Script no Container
O container foi iniciado corretamente, e o script foi executado no terminal interativo. A cada texto inserido, o hash SHA-1 correspondente foi gerado e exibido. Ao inserir o comando "sair", o script foi encerrado, confirmando o funcionamento adequado do processo de mascaramento e encerramento.

## Conclusão
A etapa foi finalizada com sucesso. O script `mascarar.py` foi desenvolvido e configurado em um container Docker, permitindo o mascaramento de dados via hash SHA-1. A imagem Docker foi construída e o container executado corretamente, gerando os hashes dos textos fornecidos e encerrando o programa de forma adequada.