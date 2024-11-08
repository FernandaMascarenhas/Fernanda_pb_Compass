# Desafio de Data Lake - Filmes e Séries

Este projeto é um desafio para construir um Data Lake que facilite a análise de dados complexos de filmes e séries, extraídos da API do TMDB e armazenados na AWS. O objetivo é organizar esses dados de forma estruturada e acessível, para responder a perguntas sobre a relação entre **duração**, **avaliações** e **popularidade** de títulos de Romance e Drama. As etapas incluem ingestão, processamento e disponibilização dos dados no Amazon S3 e consultas no Amazon Athena.

---

## Descrição do Desafio
O objetivo deste desafio é construir um Data Lake usando o Amazon S3 e AWS Glue, automatizando o processamento e transformação de dados de filmes e séries do TMDB. O projeto está estruturado em duas etapas principais:
1. Realizar a ingestão dos arquivos JSON e CSV para a camada Raw no S3.
2. Transformar e processar os dados, armazenando-os em formato Parquet na camada Trusted, para consultas e análises no Amazon Athena.

### Uso de Quatro Scripts ao Invés de Dois
Optei por dividir o código em quatro scripts distintos, em vez de usar apenas dois, para lidar melhor com a complexidade dos dados e o processo de transformação. Essa divisão permitiu:
- Separar a ingestão e transformação dos dados de filmes e séries, dada a estrutura única de cada um.
- Tratar especificamente o JSON aninhado com diferentes níveis de profundidade, garantindo que os schemas fossem configurados corretamente para filmes e séries individualmente.
- Maior flexibilidade e modularidade para ajustes e depurações, tornando mais fácil corrigir erros e adaptar o processo a diferentes tipos de análise.

---

## Estrutura do Projeto

### Etapa 1: Ingestão de Dados
Nesta etapa, eu preparei e carreguei os arquivos JSON e CSV brutos na camada **Raw** do S3, conforme a estrutura abaixo:
1. **Organização no Bucket S3:** Estruturei pastas para armazenar dados brutos na camada Raw e dados processados na camada Trusted.
2. **Ingestão dos Arquivos:** Carreguei arquivos JSON e CSV, contendo informações detalhadas de filmes e séries.
3. **Organização por Data de Ingestão:** Essa estrutura permite um controle de versões e facilita auditorias de ingestão.

### Etapa 2: Processamento e Organização
Esta etapa foca na transformação dos dados para a camada Trusted, garantindo sua estrutura e acessibilidade para análises:
1. **Leitura e Estruturação do JSON Aninhado:** O JSON possui diversas camadas, então precisei especificar o schema manualmente para que o AWS Glue conseguisse interpretar cada campo corretamente.
2. **Explosão de Arrays e Seleção de Colunas:** Usei o recurso de `explode` para dividir as colunas de arrays, facilitando o acesso e a transformação dos dados.
3. **Conversão para Parquet:** Converti os dados para Parquet com compressão `snappy`, garantindo uma leitura rápida para consultas futuras.
4. **Armazenamento na Camada Trusted:** Armazenei os dados processados na camada Trusted do S3, prontos para consultas no Athena.

---

## Motivadores e APIs Utilizadas

As APIs foram escolhidas estrategicamente para atender aos objetivos da análise e fornecer dados ricos e detalhados. Cada API trouxe informações específicas e complementares:
- **TMDB Movie API:** Fornece detalhes sobre filmes, incluindo duração, gênero, avaliação e popularidade. Essencial para análises de filmes de longa duração.
- **TMDB TV API:** Oferece dados similares para séries, permitindo comparações entre séries e filmes.
- **TMDB Genre API:** Complementa os dados principais, permitindo filtrar títulos pelos gêneros Romance e Drama.
- **TMDB Person API:** Traz informações sobre diretores e elenco, enriquecendo as análises com dados sobre as pessoas envolvidas nas produções.

---

## Componentes e Ferramentas

### AWS Glue
O AWS Glue foi a principal ferramenta para transformar e processar os dados, onde:
- **Schemas Complexos:** Defini os schemas manualmente devido à complexidade dos JSONs aninhados, garantindo a consistência dos dados.
- **Explosão de Arrays:** Usei `explode` para desmembrar arrays e facilitar a análise de dados como gênero e elenco.
- **Jobs Automatizados:** Criei jobs no Glue para cada tipo de dado, otimizando o processo de transformação.

### Criação do Database e Crawlers
Para organizar os dados:
1. **Database no Glue:** Criei um database para armazenar as tabelas geradas automaticamente pelos crawlers.
2. **Crawlers para Catalogação:** Utilizei crawlers para mapear os arquivos Parquet na camada Trusted para consultas no Athena.

### Consultas com Amazon Athena
Utilizei o Athena para explorar os dados estruturados:
1. **Consultas SQL:** Acesso direto às tabelas no Glue Catalog, possibilitando explorar métricas como médias de avaliação, número de votos e popularidade.
2. **Análises em Tempo Real:** Consultas rápidas e eficientes diretamente no Athena.

---

## Dificuldades Enfrentadas

O processo trouxe desafios técnicos, especialmente:
1. **Familiarização com o AWS Glue:** Entender a estrutura dos DynamicFrames e a integração com Spark demandou uma curva de aprendizado.
2. **Manipulação do JSON Aninhado:** O principal desafio foi acessar e transformar os dados JSON. Cada camada do JSON precisou de uma definição manual de schema, com campos e tipos específicos, o que demandou tentativas e ajustes contínuos até que o processo funcionasse de forma fluida.

---

## Questões de Análise

A análise que proponho tem como foco examinar a relação entre a **duração** dos filmes e séries e suas **avaliações** e **popularidade**. Com isso, espero responder as seguintes perguntas:

1. **Filmes/séries de maior duração tendem a receber notas mais altas?**  
   - Busco identificar se existe uma correlação entre a duração dos filmes/séries e suas notas médias. Essa análise pode revelar tendências de avaliação para títulos mais longos.

2. **Existe uma duração ideal para filmes de Romance e Drama, considerando a nota média e o número de votos?**  
   - Para os gêneros Romance e Drama, pretendo verificar se há uma "duração ideal" que favoreça uma avaliação positiva e mais votos, revelando um padrão de preferência.

3. **Qual é o tempo médio de duração dos filmes e séries mais bem avaliados?**  
   - Analisarei a duração média dos títulos mais bem avaliados, procurando entender se existe uma tendência de duração associada a uma avaliação elevada.

4. **Os títulos com maiores tempos de duração também são os mais populares, conforme o número de votos?**  
   - Quero entender se a duração tem impacto direto na popularidade, medindo o número de votos em relação a diferentes tempos de duração.
