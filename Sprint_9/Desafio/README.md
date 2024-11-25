## **Descrição do Desafio**

O desafio consiste na construção de um **Data Lake** que permite organizar, processar e analisar dados de filmes e séries. A arquitetura do Data Lake está dividida em camadas específicas, sendo a **Refined Zone** o foco da **Entrega 4**. Nessa camada, os dados são refinados e organizados com base em um modelo multidimensional para facilitar análises e consultas futuras, preparando-os para visualização com ferramentas como o **Amazon QuickSight**.

A entrega inclui os seguintes passos:
1. Modelagem multidimensional da Refined Zone.
2. Processamento dos dados da Trusted Zone para a Refined Zone utilizando o **AWS Glue** e **Apache Spark**.
3. Criação de tabelas e, se necessário, views no **AWS Glue Data Catalog**.
4. Disponibilização dos dados no formato Parquet para consultas futuras.

---

## **Estrutura do Projeto**

### **Camadas do Data Lake**

1. **Raw Zone**: Contém os dados brutos obtidos de diversas fontes.
2. **Trusted Zone**: Contém dados processados, validados e integrados das fontes.
3. **Refined Zone**: Contém dados transformados e organizados de acordo com o modelo multidimensional para análise.

---

## **Entrega 4 - Camada Refined**

### **Objetivo**

Transformar os dados da Trusted Zone, aplicando um modelo multidimensional e salvando-os na Refined Zone. Esses dados serão usados para análises e visualizações no futuro.

---

## **Etapas Realizadas**

### **1. Modelagem Multidimensional**
Foi desenvolvido um modelo multidimensional para os dados de filmes e séries, contendo:
- **Tabelas de Dimensão**: Representam os aspectos descritivos das métricas (ex.: gênero, duração, tempo, nota).
- **Tabela Fato**: Consolida métricas e permite a análise das dimensões.

As dimensões incluem:
- **Gênero**: Classificação dos filmes e séries por categorias de gênero.
- **Tempo**: Datas de lançamento, término e outros marcos temporais.
- **Duração**: Classificação dos títulos em faixas (curta, média, longa).
- **Nota**: Agrega as notas médias de IMDb e TMDb, bem como o total de votos.

A tabela fato consolida dados como título, gênero, tempo de duração, popularidade, média de notas e total de votos.

---

### **2. Processamento com AWS Glue**

Utilizamos o **AWS Glue** para processar os dados da Trusted Zone e armazená-los na Refined Zone. O script desenvolvido realiza as seguintes tarefas:

#### **Filmes**
1. Carregamento de dados das fontes (CSV e JSON) localizadas na Trusted Zone.
2. Realização de um *inner join* entre as duas fontes, combinando registros com base no título e ano de lançamento.
3. Seleção e renomeação das colunas para padronizar os dados refinados.
4. Criação e gravação das tabelas de dimensão e tabela fato no formato Parquet na Refined Zone.

#### **Séries**
1. Carregamento de dados das fontes (CSV e JSON) localizadas na Trusted Zone.
2. Combinação de registros com base no título e ano de lançamento.
3. Seleção e renomeação das colunas para organizar os dados refinados.
4. Criação e gravação das tabelas de dimensão e tabela fato no formato Parquet na Refined Zone.

---

### **3. Organização dos Dados na Refined Zone**

Os dados refinados foram organizados em diretórios no Amazon S3 para facilitar o acesso e análise. A estrutura de pastas é a seguinte:

```plaintext
s3://desafio-final-fer/Refined/
    ├── movies/
    │   ├── dim_genero/
    │   ├── dim_tempo/
    │   ├── dim_duracao/
    │   ├── dim_nota/
    │   ├── fato_movies/
    ├── series/
        ├── dim_genero/
        ├── dim_tempo/
        ├── dim_duracao/
        ├── dim_nota/
        ├── fato_series/
```

---

## **Evidências**

### **Configuração e Processamento**
1. Configuração inicial no Colab para o desenvolvimento do script:  
   ![Configuração Inicial](../evidencias/colab_configuracao_inicial.png)

2. Execução bem-sucedida do job no AWS Glue:  
   ![Execução do Glue](../evidencias/glue_run.png)

---

### **Dimensões no Athena**
As tabelas de dimensão foram carregadas no **Athena**, permitindo consultas SQL para validação e análise:
1. **Dimensão Duração**:  
   ![Dimensão Duração](../evidencias/athena_dim_duracao.png)

2. **Dimensão Notas**:  
   ![Dimensão Notas](../evidencias/athena_dim_notas.png)

3. **Dimensão Tempo**:  
   ![Dimensão Tempo](../evidencias/athena_dim_tempo.png)

---

### **Tabela Fato no Athena**
Validação da tabela fato no Athena para filmes:  
![Tabela Fato Filmes](../evidencias/athena_fato_movies.png)

---

### **Processamento no Colab**
1. Criação da dimensão duração no Colab:  
   ![Dimensão Duração no Colab](../evidencias/colab_dim_duracao.png)

2. Resultados do *inner join*:  
   ![Inner Join](../evidencias/colab_inner.png)

---

## **Ferramentas Utilizadas**
- **Amazon S3**: Armazenamento dos dados em camadas.
- **AWS Glue**: Processamento e ETL para transformação dos dados.
- **Apache Spark**: Ferramenta principal para manipulação e transformação de dados.
- **AWS Glue Data Catalog**: Catálogo de tabelas e schemas para consultas no Athena.
- **Amazon Athena**: Consultas SQL para validação e análise dos dados.
