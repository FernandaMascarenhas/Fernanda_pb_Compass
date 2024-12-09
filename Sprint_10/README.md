## Evidências  

A seguir, são apresentadas as evidências do processo de criação e análise do Data Lake para filmes e séries, abrangendo consultas SQL, estruturação de dados e visualizações.

### 1. Consulta SQL de Fatos e Dimensões  
![](evidencias/consulta_sql_juntando_fatos_dimensoes.png)  
Consulta SQL utilizada para unir as tabelas de fatos e dimensões, estruturando os dados para análise.

### 2. Athena: Dimensão de Duração  
![](evidencias/athena_dim_duracao.png)  
Consulta realizada no AWS Athena para explorar a dimensão `duracao`, garantindo a categorização dos filmes com base em seu tempo de execução.

### 3. Athena: Dimensão de Notas  
![](evidencias/athena_dim_nota.png)  
Consulta utilizada para analisar a dimensão `nota`, destacando as faixas de avaliação que definem a qualidade dos filmes e séries.

### 4. Athena: Dimensão de Tempo  
![](evidencias/athena_dim_tempo.png)  
Exploração da dimensão `tempo`, categorizando os títulos por períodos e identificando padrões temporais.

### 5. Athena: Tabela de Fatos  
![](evidencias/athena_fato_movies.png)  
Tabela de fatos `movies` gerada no AWS Athena, integrando informações das dimensões e consolidando os dados refinados.

### 6. Visualização no QuickSight  
![](evidencias/quicksight.png)  
Exemplo de visualização gerada no AWS QuickSight, permitindo identificar tendências e padrões nos dados analisados.

### 7. QuickSight: Atributos Selecionados  
![](evidencias/quicksight_atributos.png)  
Tela do QuickSight mostrando os atributos utilizados para compor as visualizações.

### 8. QuickSight: Conjunto de Dados  
![](evidencias/quicksight_conjunto_dados.png)  
Configuração do conjunto de dados no QuickSight, demonstrando como os dados foram integrados a partir do S3.

### 9. Estrutura no S3: Bucket Desafio  
![](evidencias/s3_bucket_desafio.png)  
Organização do bucket S3 criado para o desafio, com as camadas `raw`, `trusted` e `refined`.

### 10. Camada Refined no S3  
![](evidencias/s3_refined_movies.png)  
Captura da camada `refined` no bucket S3, contendo os dados processados e prontos para consumo.

### 11. Camada Trusted no S3  
![](evidencias/s3_trusted.png)  
Exemplo da camada `trusted` no bucket S3, com dados validados e formatados.

### 12. Atributos das Tabelas  
![](evidencias/tabelas_atributos.png)  
Resumo dos atributos presentes nas tabelas.

# Certificados

## Data & Analytics com AWS
Certificado obtido pelo curso de Data & Analytics com AWS, por concluir a trilha e desafio da Sprint 10.

![Data & Analytics com AWS](certificados/Data_Analytics_PB_AWS_Novo_10_10.jpg)

## Complete Introduction to Amazon QuickSight
Certificado obtido na plataforma Udemy, com contúdos para aprender a usar o Amazon QuickSight para criar análises dinâmicas, relatórios e painéis.

![Git e GitHub do básico ao avançado](certificados/Complete_Introduction_to_Amazon_QuickSight.jpg)


