# Exercícios

### 1. Lab AWS Athena

Este exercício foi voltado para explorar o serviço AWS Athena, que permite consultas SQL em dados armazenados no S3. O laboratório começou com a configuração básica, como a criação de buckets e upload de arquivos CSV para o S3. Em seguida, configuramos o Athena para utilizar uma pasta do S3 como local de armazenamento dos resultados de consultas. A partir daí, criamos um banco de dados e tabelas com base nos dados de logs do Amazon CloudFront e executamos consultas SQL.

As etapas principais incluíram:
- Criação de um bucket e upload de arquivos CSV.
- Configuração do local de resultados no S3 para as consultas do Athena.
- Criação de um banco de dados e tabelas no Athena.
- Execução de consultas SQL para analisar os dados, como listagem dos nomes mais usados por década.

### 2. Lab AWS Lambda

Neste exercício, foi implementada uma função Lambda que acessava um arquivo CSV armazenado no S3, utilizando bibliotecas como Pandas e Numpy. A função foi desenvolvida para contar o número de linhas no arquivo CSV. No entanto, o ambiente padrão do Lambda não inclui a biblioteca Pandas, então foi necessário criar uma Layer (camada) customizada. Para isso, foi utilizado Docker para construir um ambiente Linux com as dependências necessárias, compactando as bibliotecas e carregando-as como uma Layer na função Lambda.

As etapas principais foram:
- Criação da função Lambda com Python 3.7.
- Desenvolvimento do código que acessa o arquivo no S3 e realiza a contagem de linhas.
- Criação de uma Layer com as bibliotecas Pandas e Numpy utilizando Docker.
- Teste e deploy da função Lambda com a Layer aplicada.

# Evidências


Aqui estão as evidências organizadas em duas partes: a primeira com as atividades de laboratório (Athena e Lambda), e a segunda com as evidências relacionadas à resolução do desafio de ingestão de dados.


### 1. **Evidências dos Exercícios de Laboratório**

#### AWS Athena:
Durante o laboratório, foi realizado o processamento de dados usando o **Athena** para consultas SQL diretamente sobre arquivos no S3. As seguintes evidências demonstram a criação de tabelas e consultas executadas.

- **Tabelas Criadas no Athena**  
  ![Tabelas Criadas no Athena](evidencias/lab/athena_tabelas_criadas.png)

- **Consultas Executadas no Athena**  
  ![Consultas no Athena](evidencias/lab/athena_consultas_1.png)

#### AWS Lambda:
Foi configurada uma função **AWS Lambda** para executar o processamento de dados. Foram incluídas camadas personalizadas para facilitar o processamento dos arquivos.

- **Imagem Criada**  
  ![Imagem Criada](evidencias/lab/lambda_1.png)

- **Camada Criada e Adicionada à Função Lambda**  
  ![Camada Criada no Lambda](evidencias/lab/lambda_camada_criada.png)  
  ![Camada Adicionada ao Lambda](evidencias/lab/lambda_camada_adicionada.png)

### 2. **Evidências da Resolução do Desafio**

O desafio teve como objetivo a **ingestão de arquivos CSV de filmes e séries para a RAW Zone de um bucket S3**. Esse processo foi automatizado utilizando um container Docker que executa o upload dos arquivos CSV. A seguir estão as evidências do desenvolvimento e execução.

#### Automação com Docker:
- **Construção da Imagem Docker**  
  ![Docker Build](evidencias/docker_build.png)

- **Execução Bem-sucedida do Container Docker**  
  ![Docker Run Sucesso](evidencias/docker_run_sucesso.png)

#### Buckets Criados no S3:
- **Bucket para Filmes Criado no S3**  
  ![Bucket Filmes](evidencias/bucket_movies.png)

- **Bucket para Séries Criado no S3**  
  ![Bucket Séries](evidencias/bucket_series.png)

Essas evidências comprovam a execução dos exercícios práticos e a conclusão do desafio de ingestão de dados para a RAW Zone no S3, incluindo o uso de AWS Lambda, Athena e Docker para automação do processo.

# Certificados

## AWS Skill Builder - Fundamentals of Analytics on AWS – Part 1 (Portuguese)

Certificado obtido na plataforma AWS Skill Builder, cobrindo os fundamentos da análise de dados na AWS.

[Acesse o certificado](certificados/Noções_básicas_de_Analytics_na_AWS–Parte1.pdf)

## AWS Skill Builder - Fundamentals of Analytics on AWS – Part 2 (Portuguese)

Certificado obtido na plataforma AWS Skill Builder, dando continuidade aos fundamentos da análise de dados na AWS.

[Acesse o certificado](certificados/Fundamentos_de_analytics_na_AWS–Parte2.pdf)

## AWS Skill Builder - Serverless Analytics (Portuguese)

Certificado obtido na plataforma AWS Skill Builder, abordando a análise de dados sem servidor.

[Acesse o certificado](certificados/Serverless_Analytics.pdf)

## AWS Skill Builder - Introduction to Amazon Athena (Portuguese)

Certificado obtido na plataforma AWS Skill Builder, introduzindo o uso do Amazon Athena para consultas SQL em dados armazenados no S3.

[Acesse o certificado](certificados/Introduction_to_Amazon_Athena.pdf)

## AWS Skill Builder - AWS Glue Getting Started

Certificado obtido na plataforma AWS Skill Builder, iniciando o uso do AWS Glue para integração de dados.

[Acesse o certificado](certificados/AWS_Glue_Getting_Started.pdf)

## AWS Skill Builder - Amazon EMR Getting Started

Certificado obtido na plataforma AWS Skill Builder, cobrindo os conceitos iniciais do Amazon EMR para processamento de big data.

[Acesse o certificado](certificados/Amazon_EMR_Getting_Started.pdf)

## AWS Skill Builder - Getting Started with Amazon Redshift

Certificado obtido na plataforma AWS Skill Builder, introduzindo o Amazon Redshift para data warehousing.

[Acesse o certificado](certificados/Getting_Started_with_Amazon_Redshift.pdf)

## AWS Skill Builder - Best Practices for Data Warehousing with Amazon Redshift (Portuguese)

Certificado obtido na plataforma AWS Skill Builder, focando nas melhores práticas de data warehousing utilizando Amazon Redshift.

[Acesse o certificado](certificados/Best_Practices_for_Data_Warehousing_with_Amazon_Redshift.pdf)

## AWS Skill Builder - Amazon QuickSight - Getting Started

Certificado obtido na plataforma AWS Skill Builder, cobrindo os fundamentos do Amazon QuickSight para visualização de dados.

[Acesse o certificado](certificados/Amazon_QuickSight-Getting_Started.pdf)

## Data & Analytics com AWS

Certificado obtido pelo curso de Data & Analytics com AWS, por concluir a trilha e desafio da Sprint 6.

![Data & Analytics com AWS - Sprint 6](certificados/Data&Analytics-PB-AWS-Novo-6-10.jpg)
