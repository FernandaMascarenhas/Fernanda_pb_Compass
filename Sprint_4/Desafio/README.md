# Desafio Docker - Imagens e Containers

Este repositório documenta a solução para um desafio prático envolvendo a construção e gerenciamento de containers Docker. O projeto foi dividido em três etapas, cada uma abordando diferentes aspectos do uso de Docker, incluindo a criação de imagens, reutilização de containers, e execução interativa com entrada de dados via terminal.

## Estrutura do Projeto

### Etapa 1: Construção de uma Imagem Docker

Nesta etapa, o objetivo foi construir uma imagem Docker a partir de um arquivo `Dockerfile` que execute o script Python `carguru.py`. O `Dockerfile` foi responsável por instalar as dependências e configurar o ambiente necessário para rodar o script automaticamente dentro do container.

- **Arquivo `Dockerfile`:** Criado com base na imagem oficial do Python.
- **Script `carguru.py`:** O script foi incluído no processo de construção e executado como a entrada principal da imagem.

O processo incluiu:
- Construção da imagem a partir do `Dockerfile` usando o comando `docker build`.
- Execução do container a partir da imagem utilizando `docker run`.

Mais detalhes sobre essa etapa, incluindo os comandos utilizados, podem ser encontrados no **[Relatório da Etapa 1](etapa-1/entrega.md)**.

### Etapa 2: Reutilização de Containers Docker

Aqui, foi investigada a possibilidade de reutilizar containers parados. A solução explorou como reiniciar containers que já foram criados e estão em estado de pausa. Descobriu-se que containers podem ser reiniciados enquanto não forem removidos, o que permite seu reaproveitamento para economizar tempo de inicialização.

Os principais tópicos abordados foram:
- Uso do comando `docker start` para reiniciar containers parados.
- Explicação sobre as diferenças entre containers parados, removidos e novos.

Para uma explicação detalhada sobre os comandos e conceitos envolvidos, consulte o **[Relatório da Etapa 2](etapa-2/entrega.md)**.

### Etapa 3: Execução de um Container Interativo

A terceira etapa focou na criação de um container interativo que executa um script Python capaz de receber entradas durante sua execução. O script implementa um simples algoritmo que:
1. Recebe uma string via `input`.
2. Gera o hash SHA-1 da string.
3. Exibe o hash gerado na tela.
4. Repete o processo indefinidamente.

Para essa etapa:
- Um novo `Dockerfile` foi construído para incluir o script Python.
- A imagem resultante foi nomeada como `mascarar-dados`.
- O container foi executado de maneira interativa, aceitando inputs durante sua execução.

Os comandos utilizados para construir e executar o container interativo, juntamente com o código do script Python, estão documentados no **[Relatório da Etapa 3](etapa-3/entrega.md)**.

Aqui está a adição de como rodar os arquivos no seu README:

## Como executar?

Para executar os scripts Python utilizando Docker, siga as instruções abaixo para cada etapa do projeto.

### Etapa 1: Construção de uma Imagem Docker

1. Navegue até o diretório que contém o Dockerfile.
2. Construa a imagem Docker utilizando o comando:
   ```bash
   docker build -t nome-da-imagem .
   ```
3. Execute o container a partir da imagem criada:
   ```bash
   docker run nome-da-imagem
   ```

### Etapa 2: Reutilização de Containers Docker

1. Liste os containers existentes (incluindo os parados):
   ```bash
   docker ps -a
   ```
2. Reinicie um container parado utilizando o comando:
   ```bash
   docker start id-do-container
   ```

### Etapa 3: Execução de um Container Interativo

1. Navegue até o diretório que contém o Dockerfile da Etapa 3.
2. Construa a imagem Docker:
   ```bash
   docker build -t mascarar-dados .
   ```
3. Execute o container de maneira interativa:
   ```bash
   docker run -it mascarar-dados
   ```

Agora, você poderá rodar os scripts conforme descrito nas respectivas etapas.

## Desafios Encontrados

Durante o desenvolvimento do projeto, alguns desafios técnicos foram superados:

1. **Problemas ao construir a imagem Docker:**
   - Inicialmente, a imagem falhou na construção devido a um erro no contexto de build. O erro foi corrigido ao garantir que o diretório correto fosse utilizado no comando `docker build`, com o ajuste do caminho de contexto (`.`).

2. **Dificuldade em reutilizar containers parados:**
   - Houve confusão sobre o conceito de containers "parados" versus "removidos". Após uma revisão, ficou claro que containers parados podem ser reutilizados enquanto containers removidos não, a menos que sejam recriados. O comando `docker start` se mostrou fundamental para essa reutilização.

3. **Execução interativa no Docker:**
   - Um dos desafios na terceira etapa foi configurar o container para receber inputs em tempo real. Isso exigiu o uso da flag `-it` ao executar o container com `docker run`, o que possibilitou a interação direta com o terminal durante a execução do script.