# Relatório da Etapa I

## Descrição
O objetivo desta etapa foi construir uma imagem Docker a partir de um arquivo de instruções `Dockerfile` que permitisse a execução do script `carguru.py`. Após a construção da imagem, um container deveria ser iniciado para rodar o script automaticamente, verificando a funcionalidade correta dentro do ambiente isolado do Docker.

## Passos realizados:

1. **Criação do Dockerfile**:
   Um `Dockerfile` foi criado contendo as seguintes instruções:

   ```
   FROM python:3.10
   WORKDIR /app
   COPY carguru.py /app/
   CMD ["python", "carguru.py"]
   ```

   - `FROM python:3.10`: Utiliza a imagem base do Python 3.10.
   - `WORKDIR /app`: Define o diretório de trabalho como `/app` dentro do container.
   - `COPY carguru.py /app/`: Copia o arquivo `carguru.py` para o diretório de trabalho.
   - `CMD ["python", "carguru.py"]`: Define o comando a ser executado quando o container for iniciado, rodando o script Python.

2. **Construção da Imagem**:
   O comando para construir a imagem foi inicialmente executado como:

   ```
   docker build -t carguru-image
   ```

   Esse comando estava incompleto, levando a um erro que foi corrigido ao adicionar o diretório atual (`.`) no final:

   ```
   docker build -t carguru-image .
   ```

   Após a correção, a imagem foi construída com sucesso.

3. **Execução do Container**:
   Com a imagem pronta, o container foi executado utilizando o comando:

   ```
   sudo docker run carguru-image
   ```

   A execução foi bem-sucedida, e o script `carguru.py` gerou a saída esperada.

4. **Listagem de Containers Finalizados**:
   Após a execução, foi verificado o estado dos containers com o comando:

   ```
   sudo docker ps -a
   ```

   Esse comando permitiu listar todos os containers, incluindo os já finalizados.

5. **Verificação dentro do Container**:
   Para garantir que o arquivo `carguru.py` estava presente e funcionando corretamente, foi realizado um acesso ao ambiente do container com:

   ```
   sudo docker run -it carguru-image /bin/bash
   ```

   Dentro do container, o arquivo `carguru.py` foi listado no diretório `/app` e executado manualmente, confirmando que o script estava operando corretamente.

## Dificuldade Encontradas:

1. **Erro no Comando de Construção**:
   A principal dificuldade foi durante a execução do comando de build da imagem. O erro ocorreu porque o diretório atual (`.`) não foi especificado, resultando na mensagem:

   ```
   ERROR: "docker buildx build" requires exactly 1 argument.
   ```

   Esse erro foi corrigido ao adicionar o ponto (`.`) no final do comando de build, indicando o diretório atual como contexto de construção.

2. **Familiarização com Docker**:
   Outro desafio foi relacionado à verificação manual dentro do container para garantir que o script `carguru.py` estava presente e funcionando. Isso exigiu o uso do comando interativo `docker run -it` para acessar o terminal do container e rodar o script manualmente, procedimento necessário para depuração e verificação final.

## Conclusão:
A etapa foi finalizada com sucesso após a correção do comando de build. A imagem Docker foi construída corretamente e o script `carguru.py` executado dentro do container gerou os resultados esperados. A verificação manual confirmou a integridade e funcionalidade do ambiente dentro do container. Todas as evidências foram registradas em prints.