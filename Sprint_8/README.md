# Exercícios

Abaixo, estão os exercícios detalhados, explicando as atividades realizadas e os objetivos de aprendizado, com links para os arquivos correspondentes.

## Geração de Massa de Dados

### 1. Geração de Massa de Dados com Inteiros Aleatórios

- **Objetivo**: Manipular listas e usar métodos específicos do Python, como `reverse()`, para inverter a ordem dos elementos. Esse exercício oferece prática em gerar dados aleatórios e reordená-los.
- **Implementação**: Foi criada uma lista de 250 números inteiros aleatórios. Em seguida, a lista foi exibida na ordem original e invertida usando o método `reverse()`.

**Arquivo:** [exercicios\geracao_e_massa_de_dados\etapa1-lista_inteiros.py](exercicios\geracao_e_massa_de_dados\etapa1-lista_inteiros.py)

### 2. Ordenação e Salvamento de Dados em CSV

- **Objetivo**: Trabalhar com ordenação e armazenamento de dados em formato CSV, utilizando uma lista de nomes de animais. Este exercício ajuda a entender como organizar e persistir dados para análise e uso posterior.
- **Implementação**: Inicializamos uma lista com 20 nomes de animais e a ordenamos alfabeticamente. Cada nome foi exibido individualmente e salvo em um arquivo CSV, com um nome por linha.

**Arquivo:** [exercicios\geracao_e_massa_de_dados\etapa2-animais.py](exercicios\geracao_e_massa_de_dados\etapa2-animais.py)

**CSV Gerado:** [animais.csv](exercicios\geracao_e_massa_de_dados\animais.csv)

### 3. Geração de Nomes Aleatórios em Grande Volume

- **Objetivo**: Este exercício explora a geração de uma massa de dados com nomes aleatórios, utilizando bibliotecas específicas para a criação de uma lista com milhões de registros. O exercício visa à prática de controle de aleatoriedade e geração eficiente de grandes volumes de dados.
- **Implementação**: Utilizamos uma biblioteca para gerar uma lista inicial de 3.000 nomes únicos. Depois, a lista foi expandida para 10 milhões de nomes aleatórios selecionados da lista inicial e, por fim, foram salvos em um arquivo de texto.

**Script:** [exercicios\geracao_e_massa_de_dados\etapa3-nomes.py](exercicios\geracao_e_massa_de_dados\etapa3-nomes.py)

**Arquivo Gerado:** [nomes_aleatorios.txt](exercicios\geracao_e_massa_de_dados\nomes_aleatorios.txt)

## Apache Spark

Este exercício envolve o uso de Apache Spark para manipulação e análise de dados em um conjunto de registros de nomes. Foi realizado no Google Colab, configurando o ambiente e aplicando diversas transformações e consultas SQL. Abaixo está uma descrição das etapas realizadas, com links para os arquivos de saída gerados.

### **Etapa 1: Preparar o Ambiente e Carregar o Arquivo no Spark**

- **Objetivo**: Configurar o ambiente Spark no Colab e carregar um arquivo de nomes aleatórios em um DataFrame Spark.
- **Implementação**: Instalamos o Java e configuramos o Apache Spark. Em seguida, carregamos um arquivo de nomes aleatórios (`nomes_aleatorios.txt`) para um DataFrame.

**Arquivo do Notebook:** [exercicios\spark\exercicio_sprint8.ipynb](exercicios\spark\exercicio_sprint8.ipynb)

### **Etapa 2: Visualizar e Renomear Colunas**

- **Objetivo**: Conferir e renomear a coluna automaticamente criada, ajustando o DataFrame para melhor manipulação.
- **Implementação**: Renomeamos a coluna `_c0` para `Nomes` e visualizamos o esquema e as primeiras linhas do DataFrame para confirmação.

### **Etapa 3: Adicionar uma Coluna de Escolaridade com Valores Aleatórios**

- **Objetivo**: Adicionar variabilidade ao DataFrame incluindo uma coluna com valores aleatórios de escolaridade (Fundamental, Médio, Superior).
- **Implementação**: Usamos uma função condicional para inserir valores aleatórios na nova coluna "Escolaridade".

### **Etapa 4: Adicionar uma Coluna de País com Valores Aleatórios**

- **Objetivo**: Incluir uma coluna com valores aleatórios de países da América do Sul para diversificar o conjunto de dados.
- **Implementação**: Adicionamos uma coluna "Pais" com países aleatórios usando uma expressão Spark.

### **Etapa 5: Adicionar uma Coluna com Ano de Nascimento Aleatório**

- **Objetivo**: Ampliar o conjunto de dados com uma coluna que gera anos de nascimento aleatórios entre 1945 e 2010.
- **Implementação**: Geramos valores aleatórios para "AnoNascimento" no intervalo especificado e exportamos o DataFrame resultante para CSV.

**Arquivo CSV Gerado:** [df_nomes_1.csv](exercicios\spark\df_nomes_1.csv)

### **Etapa 6: Selecionar Pessoas Nascidas a Partir do Ano 2000**

- **Objetivo**: Filtrar registros para visualizar apenas pessoas nascidas a partir do ano 2000.
- **Implementação**: Utilizamos uma cláusula de filtragem para selecionar registros com "AnoNascimento" >= 2000.

### **Etapa 7: Usar Spark SQL para Filtrar Pessoas Nascidas a Partir de 2000**

- **Objetivo**: Praticar o uso de SQL no Spark para realizar o mesmo filtro de ano, mas com comandos SQL.
- **Implementação**: Criamos uma tabela temporária e executamos uma consulta SQL para selecionar pessoas nascidas a partir de 2000.

### **Etapa 8: Contar Pessoas da Geração Millennials**

- **Objetivo**: Contar o número de pessoas nascidas entre 1980 e 1994, representando a geração Millennials.
- **Implementação**: Filtramos e contamos as ocorrências dessa geração usando o Spark DataFrame API.

### **Etapa 9: Contar Pessoas da Geração Millennials com Spark SQL**

- **Objetivo**: Realizar a contagem de Millennials, desta vez utilizando uma consulta SQL no Spark.
- **Implementação**: Executamos uma consulta SQL para contar os registros de Millennials (1980-1994).

### **Etapa 10: Contar Pessoas por País e Geração**

- **Objetivo**: Contar pessoas por país e classificação geracional (Baby Boomers, Geração X, Millennials, Geração Z).
- **Implementação**: Utilizamos uma consulta SQL para agrupar e contar registros por país e geração, e os resultados foram exportados para um CSV.

**Arquivo CSV Gerado com Contagem por País e Geração:** [df_resultado_por_pais_geracao.csv](exercicios\spark\df_resultado_por_pais_geracao.csv)

Essas etapas ilustram como configurar e manipular dados com Spark, realizar filtragens, criar colunas aleatórias, e aplicar consultas SQL para análise de dados complexa em massa.

## API do TMDB

Criei uma conta no [TMDB](https://www.themoviedb.org/) para obter a chave de API necessária. A chave foi salva em um arquivo `.env` no diretório do projeto como `TMDB_KEY=<sua_chave_api>`, e o projeto foi configurado para usar `python-dotenv` para carregar essa variável de ambiente, garantindo a segurança das credenciais.

# Evidências

Esta seção apresenta evidências das etapas executadas e dos resultados obtidos no desafio. Cada imagem demonstra um aspecto específico da implementação e das consultas realizadas.

## 1. Falhas e Desafios ao Acessar o JSON Aninhado
Durante o processo de configuração do schema manualmente, algumas falhas ocorreram ao tentar acessar os dados JSON aninhados. Abaixo estão algumas evidências desses desafios:

![Evidência 1: Falhas ao acessar JSON aninhado](evidencias/falhas_acessar_json.png)

## 2. Schemas Configurados no AWS Glue
Após definir manualmente os schemas no AWS Glue, consegui estruturar os dados das camadas **Raw** e **Trusted** para os dados de filmes e séries de ambas as fontes (IMDB e TMDB).

- **Schema de Filmes IMDB (Raw):**
  ![Evidência 2: Schema dos filmes IMDB na camada Raw](evidencias/schemas_movies_imdb_raw.png)

- **Schema de Filmes IMDB (Trusted):**
  ![Evidência 3: Schema dos filmes IMDB na camada Trusted](evidencias/schemas_movies_imdb_trusted.png)

- **Schema de Filmes TMDB (Trusted):**
  ![Evidência 4: Schema dos filmes TMDB na camada Trusted](evidencias/schemas_movies_tmdb_trusted.png)

- **Schema de Séries IMDB (Raw):**
  ![Evidência 5: Schema das séries IMDB na camada Raw](evidencias/schemas_series_imdb_raw.png)

- **Schema de Séries IMDB (Trusted):**
  ![Evidência 6: Schema das séries IMDB na camada Trusted](evidencias/schemas_series_imdb_trusted.png)

- **Schema de Séries TMDB (Trusted):**
  ![Evidência 7: Schema das séries TMDB na camada Trusted](evidencias/schemas_series_tmdb_trusted.png)

## 3. Dados na Camada Trusted após Processamento
Após a execução dos scripts, os dados foram armazenados na camada Trusted, prontos para análise.

- **Filmes IMDB na Camada Trusted:**
  ![Evidência 8: Dados de filmes IMDB na camada Trusted após o processamento](evidencias/trusted_apos_script_movies_imdb.png)

- **Filmes TMDB na Camada Trusted:**
  ![Evidência 9: Dados de filmes TMDB na camada Trusted após o processamento](evidencias/trusted_apos_script_movies_tmdb.png)

- **Séries IMDB na Camada Trusted:**
  ![Evidência 10: Dados de séries IMDB na camada Trusted após o processamento](evidencias/trusted_apos_script_series_imdb.png)

- **Séries TMDB na Camada Trusted:**
  ![Evidência 11: Dados de séries TMDB na camada Trusted após o processamento](evidencias/trusted_apos_script_series_tmdb.png)

## 4. Consultas no Athena
As consultas foram realizadas no Amazon Athena para validar a estrutura e o acesso aos dados processados nas tabelas Parquet.

- **Consulta CSV - Série IMDB:**
  ![Evidência 12: Consulta no Athena para dados CSV de séries IMDB](evidencias/consulta_csv_serie_imdb.png)

- **Consulta Parquet - Filme IMDB:**
  ![Evidência 13: Consulta no Athena para dados Parquet de filmes IMDB](evidencias/consulta_parquet_movie_imdb.png)

- **Consulta Parquet - Filme TMDB:**
  ![Evidência 14: Consulta no Athena para dados Parquet de filmes TMDB](evidencias/consulta_parquet_movie_tmdb.png)

- **Consulta Parquet - Série IMDB:**
  ![Evidência 15: Consulta no Athena para dados Parquet de séries IMDB](evidencias/consulta_parquet_serie_imdb.png)

- **Consulta Parquet - Série TMDB:**
  ![Evidência 16: Consulta no Athena para dados Parquet de séries TMDB](evidencias/consulta_parquet_serie_tmdb.png)

## Evidências dos Exercícios

Aqui estão as evidências visuais dos exercícios realizados, organizadas por tema:

- **Geração e Manipulação de Dados**:
  - **Animais CSV**: Demonstrado a criação e visualização de um arquivo CSV contendo dados sobre animais. A captura de tela mostra como os dados foram organizados e salvos no arquivo.  
    ![Animais CSV](evidencias/geracao_e_massa_de_dados/csv-animais.png)
  - **Nomes Aleatórios CSV**: Evidência do arquivo CSV gerado com nomes aleatórios. A captura de tela exibe a estrutura do arquivo e os dados que foram manipulados.  
    ![Nomes Aleatórios CSV](evidencias/geracao_e_massa_de_dados/csv-nomes-aleatorios.png)
  - **Etapa 1 - Lista de Inteiros**: Evidência da execução da primeira etapa do exercício, que gerou uma lista de inteiros utilizando programação Python. A captura de tela exibe a execução correta do código.  
    ![Etapa 1 - Lista de Inteiros](evidencias/geracao_e_massa_de_dados/etapa1-lista_inteiros.png)
  - **Etapa 2 - Animais**: Evidência da segunda etapa, onde os dados sobre animais foram manipulados e exibidos de acordo com as especificações do exercício.  
    ![Etapa 2 - Animais](evidencias/geracao_e_massa_de_dados/etapa2-animais.png)
  - **Etapa 3 - Instalação de Names**: Mostra a etapa de instalação e configuração das bibliotecas necessárias para gerar e manipular os dados de nomes aleatórios, garantindo que o ambiente estivesse corretamente preparado.  
    ![Etapa 3 - Instalação de Names](evidencias/geracao_e_massa_de_dados/etapa3-install_names.png)

- **Exercícios com Apache Spark**:
  - **Configuração do Ambiente**: Captura da configuração do ambiente no Colab, incluindo a instalação do Java, Spark e a configuração das variáveis de ambiente necessárias para o funcionamento do Apache Spark.  
    ![Configuração do Ambiente](evidencias/spark/configurando_ambiente.png)
  - **Leitura do CSV - DataFrame de Nomes**: Evidência da leitura do arquivo CSV com dados de nomes aleatórios e sua transformação em um DataFrame Spark para análise posterior.  
    ![CSV - DataFrame de Nomes](evidencias/spark/csv-df-nomes.png)
  - **Contagem de Pessoas por País e Geração**: Demonstrando como foi realizada a contagem de pessoas por país e geração (Baby Boomers, Geração X, Millennials, Geração Z), com base nos dados processados e manipulados com Spark SQL.  
    ![Contagem de Pessoas por País e Geração](evidencias/spark/csv-pais-geracao.png)
  - **Etapa 1 - Carregando Arquivo no Spark**: Captura da execução da etapa inicial, que envolveu o carregamento do arquivo CSV no Spark e a visualização do DataFrame resultante.  
    ![Etapa 1 - Carregando Arquivo no Spark](evidencias/spark/etapa1-carregando_arquivo.png)
  - **Etapa 2 - Renomear Coluna "c0" para "Nomes"**: Captura da manipulação do DataFrame, onde a coluna padrão gerada foi renomeada para "Nomes".  
    ![Etapa 2 - Renomear Coluna "c0" para "Nomes"](evidencias/spark/etapa2-renomear_c0_nomes.png)
  - **Etapa 3 - Adicionar Coluna "Escolaridade"**: Mostra como foi adicionada uma nova coluna com valores aleatórios para "Escolaridade" (Fundamental, Médio, Superior), utilizando a função `rand()` para a geração de dados aleatórios.  
    ![Etapa 3 - Adicionar Coluna "Escolaridade"](evidencias/spark/etapa3-add_coluna_escolaridade.png)
  - **Etapa 4 - Adicionar Coluna "País"**: Captura da adição de uma nova coluna "País", com valores aleatórios baseados em uma lista de países da América do Sul.  
    ![Etapa 4 - Adicionar Coluna "País"](evidencias/spark/etapa4-add_coluna_pais.png)
  - **Etapa 5 - Adicionar Coluna "AnoNascimento"**: Evidência da adição de uma nova coluna "AnoNascimento", com valores aleatórios entre 1945 e 2010, para completar as informações sobre as pessoas.  
    ![Etapa 5 - Adicionar Coluna "AnoNascimento"](evidencias/spark/etapa5-add_coluna_nascimento.png)
  - **Etapa 6 - Filtrar Pessoas Nascidas Depois de 2000**: Captura de tela mostrando o filtro de dados para selecionar as pessoas nascidas após o ano 2000.  
    ![Etapa 6 - Filtrar Pessoas Nascidas Depois de 2000](evidencias/spark/etapa6-nascidos_depois_2000_com_filter.png)
  - **Etapa 7 - Filtrar com Spark SQL**: Mostra o uso do Spark SQL para realizar o mesmo filtro das pessoas nascidas após o ano 2000, através de uma consulta SQL.  
    ![Etapa 7 - Filtrar com Spark SQL](evidencias/spark/etapa7-nascidos_depois_2000_com_SQL.png)
  - **Etapa 8 e 9 - Contar Millennials**: Exibe a contagem de pessoas da geração Millennials (nascidos entre 1980 e 1994), tanto usando o método `filter()` quanto uma consulta SQL no Spark.  
    ![Etapa 8 e 9 - Contar Millennials](evidencias/spark/etapa8e9-contar_millennials.png)
  - **Etapa 10 - Contagem de Pessoas por Geração e País (SQL)**: Captura de tela mostrando a consulta SQL utilizada para contar o número de pessoas por geração e país.  
    ![Etapa 10 - Contagem de Pessoas por Geração e País](evidencias/spark/etapa10-SQL-qdade_geracao_por_pais.png)

- **Exercícios com a API TMDB**:
  - **Teste de Sucesso das Credenciais**: Evidência do teste realizado para verificar se as credenciais da API TMDB foram configuradas corretamente e estavam funcionando conforme esperado.  
    ![Teste Local Sucesso](evidencias/tmdb/teste_local_sucesso.png)

# Certificado

## Data & Analytics com AWS

Certificado obtido pelo curso de Data & Analytics com AWS, por concluir a trilha e desafio da Sprint 8.

![Data & Analytics com AWS - Sprint 8](certificados/Data&Analytics-PB-AWS-Novo-8-10.jpg)