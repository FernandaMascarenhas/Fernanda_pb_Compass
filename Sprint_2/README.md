<!-- 
# Instruções

Neste arquivo você irá apresentar suas entregas da Sprint corrente. Observe que existem 4 diretórios no exemplo: **exercícios**, **certificados** e **evidências**.

 - O diretório **exercícios** corresponde ao local onde você irá adicionar o código-fonte das atividades de codificação da Sprint, quando houver.
 - O diretório **evidências** você pode utilizar para adicionar imagens demonstrando a execução/resultados de atividades, quando necessário.
 - O diretório **certificados** é o local onde você irá armazenar os certificados dos cursos solicitados durante a sprint. O nome de cada certificado de corresponder ao título do curso.
 - O diretório **desafio** é o local onde você irá armazenar a resolução do que se pede no desafio, todos recursos que você considerar importante deverá está dentro desse diretório.

Utilize o arquivo README.md da Sprint para organizar todas as suas entregas. Faça referência aos arquivos de código-fonte. Evite colocar código diretamente no Markdown pois dificulta nossa avaliação. -->
 
<div style="text-align: justify;">

# Exercícios

## Casos de Estudo: "Biblioteca" e "Loja"

Os exercícios envolvem a execução de scripts SQL para resolver uma série de tarefas. Os resultados das consultas foram exportados para arquivos CSV.

- **Scripts SQL**:
  - `exercicios/biblioteca_script.sql`: Script com a resolução dos exercícios referentes à base de dados da biblioteca.
  - `exercicios/loja_script.sql`: Script com a resolução dos exercícios referentes à base de dados da loja.

- **Resultados (CSV)**:
  Os resultados das consultas foram exportados para a pasta `exercicios/saidas` em arquivos CSV. Cada arquivo CSV corresponde a um exercício específico.
  - `exercicios/saidas/ex1.csv`: Resultado do exercício 1.
  - `exercicios/saidas/ex2.csv`: Resultado do exercício 2.
  - `exercicios/saidas/ex3.csv`: Resultado do exercício 3.
  - `exercicios/saidas/ex4.csv`: Resultado do exercício 4.
  - `exercicios/saidas/ex5.csv`: Resultado do exercício 5.
  - `exercicios/saidas/ex6.csv`: Resultado do exercício 6.
  - `exercicios/saidas/ex7.csv`: Resultado do exercício 7.
  - `exercicios/saidas/ex8.csv`: Resultado do exercício 8.
  - `exercicios/saidas/ex9.csv`: Resultado do exercício 9.
  - `exercicios/saidas/ex10.csv`: Resultado do exercício 10.
  - `exercicios/saidas/ex11.csv`: Resultado do exercício 11.
  - `exercicios/saidas/ex12.csv`: Resultado do exercício 12.
  - `exercicios/saidas/ex13.csv`: Resultado do exercício 13.
  - `exercicios/saidas/ex14.csv`: Resultado do exercício 14.
  - `exercicios/saidas/ex15.csv`: Resultado do exercício 15.
  - `exercicios/saidas/ex16.csv`: Resultado do exercício 16.

## Exercício II - Exportação de Dados

O Exercício II envolve a exportação dos resultados de duas consultas específicas para arquivos CSV, com diferentes separadores de campo.

### Etapa 1

Exportar o resultado da query que obtém os 10 livros mais caros para um arquivo CSV. Utilizar o caractere `;` (ponto e vírgula) como separador.

- **Script SQL**:
  - `exercicios\Ex.II-exportacao_de_dados/script_etapa1.sql`: Script com a query para obter os 10 livros mais caros.
- **Resultado (CSV)**:
  - `exercicios\Ex.II-exportacao_de_dados/etapa1.csv`: Resultado da query, exportado com `;` como separador.

### Etapa 2

Exportar o resultado da query que obtém as 5 editoras com maior quantidade de livros na biblioteca para um arquivo CSV. Utilizar o caractere `|` (pipe) como separador.

- **Script SQL**:
  - `exercicios\Ex.II-exportacao_de_dados/script_etapa2.sql`: Script com a query para obter as 5 editoras com maior quantidade de livros.
- **Resultado (CSV)**:
  - `exercicios\Ex.II-exportacao_de_dados/etapa2.csv`: Resultado da query, exportado com `|` como separador.

## Desafios da Trilha Udemy

A pasta `SQL_Udemy` contém a resolução dos desafios desenvolvidos ao longo da trilha SQL para Análise de Dados na plataforma Udemy.

## Como Utilizar

1. **Executar os scripts SQL**:
   - Utilize um cliente SQL (como DBeaver, DataGrip ou o próprio prompt do SQLite) para executar os scripts fornecidos (`biblioteca_script.sql`, `loja_script.sql`, `script_etapa1.sql`, `script_etapa2.sql`).

2. **Visualizar os resultados**:
   - Os resultados das consultas estão disponíveis nos arquivos CSV dentro das pastas `exercicios/saidas` e `Ex.II-exportacao_de_dados`. Você pode abrir esses arquivos com qualquer editor de texto ou software de planilhas como Excel, Google Sheets, etc.

# Desafio

O desafio dessa Sprint consiste em duas etapas principais:

1. **Normalização:** Aplicar as formas normais (1FN, 2FN, 3FN) em uma base de dados existente, organizando os dados de forma mais eficiente e reduzindo redundâncias.
2. **Modelagem Dimensional:** Converter o modelo relacional normalizado em um modelo dimensional, que é mais adequado para análises e relatórios.

Você pode acessar o README do desafio na subpasta `Desafio` usando o link abaixo:


- [README do Desafio](Desafio/README.md)


# Evidências

Abaixo estão as evidências visuais das etapas do projeto de normalização e transformação de um banco de dados em modelo dimensional, bem como a resolução de exercícios da plataforma Udemy:

## Exercícios da Plataforma Udemy

Nas pastas `evidencias/ex_biblioteca` e `evidencias/ex_loja`, estão armazenados os prints que documentam a resolução dos exercícios 1 ao 16 da plataforma Udemy. Esses exercícios foram fundamentais para reforçar os conceitos utilizados na normalização e modelagem dimensional do banco de dados.

## Diagramas do Projeto

### 1. Diagrama Inicial
- **Arquivo:** `evidencias/diagrama_inicial.png`
- **Descrição:** Este diagrama mostra a estrutura original da tabela `tb_locacao` antes do início do processo de normalização. Ele serve como base para as modificações realizadas nas etapas subsequentes.

  ![Diagrama Inicial](evidencias/diagrama_inicial.png)

### 2. Diagrama 2FN
- **Arquivo:** `evidencias/2FN.png`
- **Descrição:** Após a normalização da tabela para a Segunda Forma Normal (2FN), este diagrama foi gerado para ilustrar a nova estrutura do banco de dados, onde as redundâncias e dependências parciais foram eliminadas.

  ![Diagrama 2FN](evidencias/2FN.png)

### 3. Diagrama 3FN
- **Arquivo:** `evidencias/normalizada.png`
- **Descrição:** Este diagrama representa o banco de dados após a normalização para a Terceira Forma Normal (3FN), onde todas as dependências transitivas foram removidas, garantindo que todos os atributos não-chave dependam apenas da chave primária.

  ![Diagrama 3FN](evidencias/normalizada.png)

### 4. Diagrama Dimensional
- **Arquivo:** `evidencias/dimensional.png`
- **Descrição:** A transformação para o modelo dimensional é representada neste diagrama. Ele ilustra a nova organização dos dados em tabelas de fato e de dimensão, otimizada para consultas analíticas e relatórios.

  ![Diagrama Dimensional](evidencias/dimensional.png)

## Logs de Execução

### 1. Logs da Criação do Modelo Dimensional
- **Arquivo:** `evidencias/log_criacao_dimencional.png`
- **Descrição:** Este log foi gerado após a execução do script que cria as tabelas do modelo dimensional. Ele documenta a execução bem-sucedida das operações SQL e a criação das tabelas.

  ![Log Criação Dimensional](evidencias/log_criacao_dimencional.png)

### 2. Logs da Inserção de Dados
- **Arquivo:** `evidencias/log_insercao_dados.png`
- **Descrição:** Este log registra as operações realizadas durante a inserção de dados nas tabelas do modelo dimensional, comprovando que os dados foram corretamente migrados e distribuídos entre as tabelas de fato e de dimensão.

  ![Log Inserção Dados](evidencias/log_insercao_dados.png)

### 3. Logs da Criação de Views
- **Arquivo:** `evidencias/log_criacao_views.png`
- **Descrição:** Este log mostra as operações executadas para a criação das views no modelo dimensional. As views foram criadas para facilitar a consulta e a agregação de dados, tornando o modelo mais acessível para análises.

  ![Log Criação Views](evidencias/log_criacao_views.png)

# Certificados

## Data & Analytics com AWS
Certificado obtido pelo curso de Data & Analytics com AWS, por concluir a trilha e desafio da Sprint 2.

![Data & Analytics com AWS - Sprint 2](certificados/Data&Analytics_PB_AWS_Novo_2_10.jpg)

## SQL para Análise de Dados - Do básico ao avançado
Certificado obtido na plataforma Udemy, abrangendo conceitos básicos a avançados em SQL para análise de dados.

![SQL para Análise de Dados](certificados/SQL_para_Analise_de_Dados-Do_basico_ao_avancado.jpg)


</div>
