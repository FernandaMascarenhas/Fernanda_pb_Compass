Claro! Vou estruturar o README e incluir tópicos detalhados das etapas 1 e 2, conforme os relatórios que você enviou, destacando as abordagens e decisões técnicas para cada fase do projeto.

---

# Desafio de Data Lake - Filmes e Séries

## Visão Geral
Este projeto é um desafio para construir um Data Lake de análise de dados de filmes e séries, utilizando dados extraídos da API do TMDB e armazenados na AWS. O Data Lake foi projetado para permitir a análise de métricas como duração, avaliações e popularidade, especificamente para os gêneros Romance e Drama, facilitando consultas complexas de dados com o Amazon Athena.

---

## Objetivo do Projeto
O principal objetivo deste desafio é implementar um Data Lake na AWS que facilite a ingestão, processamento e disponibilização de dados de filmes e séries, com foco em análises profundas de duração e qualidade dos títulos. Para isso, o projeto é dividido em duas etapas principais:
1. **Etapa 1 - Ingestão dos Arquivos Brutos para o S3**
2. **Etapa 2 - Processamento e Organização dos Dados para Consultas no Athena**

### Questões Analisadas
O Data Lake foi estruturado para responder a questões específicas de análise, incluindo:
- Relação entre a duração de títulos e a avaliação recebida.
- Identificação da "duração ideal" de filmes e séries baseando-se na média de notas e número de votos.
- Determinação de quais títulos mais longos também são os mais populares em termos de avaliação e quantidade de votos.

---

## Estrutura do Projeto

### Organização do Amazon S3
Para facilitar o gerenciamento e controle das versões dos dados, o bucket S3 foi estruturado nas camadas **Raw** e **Trusted**, com a seguinte organização:

- `s3://desafio-final-fer/Raw/Local/CSV/` - Dados brutos em CSV.
- `s3://desafio-final-fer/Raw/TMDB/` - Dados brutos em JSON.
- `s3://desafio-final-fer/Trusted/` - Dados processados em formato Parquet.

### Estrutura dos Dados CSV
Os dados de filmes e séries incluem diversas informações, com destaque para:
- **Séries:** Campos como `id`, `tituloPincipal`, `anoTermino`, `genero` e `numeroVotos`.
- **Filmes:** Campos como `id`, `tituloOriginal`, `anoLancamento` e `genero`.

### Estrutura dos Dados JSON
Os dados de filmes e séries extraídos da API do TMDB incluem diversas informações, com destaque para:
- **Filmes:** Campos como `id`, `title`, `release_date`, `genre_ids`, `vote_average`, e `vote_count`.
- **Séries:** Campos como `id`, `name`, `first_air_date`, `genre_ids`, `popularity`, e `vote_count`.

Esses campos servem de base para as análises no Amazon Athena.

---

## Etapa 1: Ingestão de Dados Brutos para o S3

Na primeira etapa, os dados brutos foram coletados e organizados no Amazon S3 para que a transformação e o processamento pudessem ser realizados em seguida.

1. **Aquisição e Armazenamento dos Arquivos Brutos**
   - Arquivos JSON e CSV contendo informações detalhadas de filmes e séries foram carregados para o bucket S3 na camada **Raw**. Esta estrutura facilita o controle de versões e auditorias de ingestão.

2. **Organização e Estruturação dos Dados**
   - Os dados foram separados por data de ingestão, e a camada Raw foi estruturada para permitir que as futuras cargas se mantenham organizadas e com fácil rastreabilidade.

3. **Configuração da Arquitetura de Diretórios**
   - Utilizamos uma estrutura de diretórios baseada em pastas específicas para cada tipo de dado (filmes e séries), organizando os dados de forma clara e intuitiva no S3.

4. **Controle e Automação do Processo de Ingestão**
   - Scripts foram configurados para automatizar a ingestão, garantindo consistência e uma estrutura organizada ao longo do tempo, essencial para gerenciar diferentes atualizações dos dados.

---

## Etapa 2: Processamento e Organização dos Dados no AWS Glue para Consultas

Na segunda etapa, os dados foram transformados e armazenados na camada Trusted em formato Parquet, otimizando a eficiência das consultas no Amazon Athena.

1. **Transformação e Limpeza de Dados**
   - **Schema Manual e Explosão de Arrays:** Dados JSON aninhados exigiram a definição manual de schema para evitar erros no AWS Glue. Arrays foram manipulados com `explode` para simplificar a estrutura e facilitar o acesso aos dados.
   - **Seleção e Organização das Colunas:** Campos desnecessários foram filtrados, mantendo apenas as colunas relevantes para análise, como `title`, `release_date`, `vote_average`, `genre`, entre outros.

2. **Conversão para o Formato Parquet com Compressão**
   - O formato Parquet, com compressão `snappy`, foi escolhido para melhorar a velocidade e a eficiência das consultas no Athena, tornando o Data Lake escalável e preparado para grandes volumes de dados.

3. **Criação de Camada Trusted no S3**
   - Os dados transformados foram organizados na camada Trusted, separando filmes e séries em pastas específicas para facilitar a navegação e permitir consultas segmentadas no Athena.

4. **Catalogação e Criação de Tabelas no Glue Catalog**
   - **Database e Crawlers:** Um database no Glue foi configurado para armazenar as tabelas geradas a partir dos arquivos Parquet, automatizando o processo de catalogação com crawlers para atualização contínua das tabelas no Glue Catalog.
   - **Schema Consistente para Consultas:** Cada tabela foi configurada para refletir a estrutura de dados final, garantindo consultas consistentes e otimizadas no Athena.

5. **Consultas SQL e Análises no Amazon Athena**
   - As tabelas no Athena foram configuradas para permitir uma série de consultas, explorando as métricas de popularidade, duração e avaliação de títulos. Exemplos de análises:
     - **Duração e Qualidade dos Títulos:** Avaliação de correlações entre a duração dos filmes e séries e suas avaliações.
     - **Popularidade por Gênero:** Identificação de filmes e séries mais populares nos gêneros Romance e Drama.

---

## Tecnologias Utilizadas

### Ferramentas e Serviços AWS
- **Amazon S3**: Armazenamento e organização dos dados brutos e processados.
- **AWS Glue**: Transformação e processamento dos dados, com definição de schemas e manipulação de JSONs complexos.
- **Amazon Athena**: Consultas SQL em dados estruturados para análise de métricas.
- **TMDB API**: Fonte de dados de filmes e séries, com acesso a informações detalhadas sobre duração, popularidade e avaliações.

---

## Principais Desafios e Soluções

1. **Manipulação de JSON Aninhado e Schemas Complexos**
   - Cada camada do JSON exigiu ajustes no schema, o que tornou a transformação detalhada e demandou experimentação para garantir consistência e integridade dos dados.

2. **Gerenciamento de Performance e Otimização das Consultas**
   - A escolha do formato Parquet com compressão `snappy` foi essencial para otimizar o desempenho, proporcionando consultas rápidas e eficientes, mesmo em grandes volumes de dados.

3. **Automação e Modularização dos Scripts**
   - Separação dos scripts em quatro partes independentes, para organizar os processos de ingestão e transformação, simplificando a execução e manutenção do pipeline de dados.

