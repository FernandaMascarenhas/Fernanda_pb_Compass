# Desafio de Filmes e Séries - Análise

## Descrição Geral

Este desafio envolve a construção de um Data Lake para armazenar, processar e analisar dados de filmes e séries. O objetivo é utilizar dados provenientes de arquivos CSV e da API do TMDB, passando por etapas de ingestão, armazenamento e processamento para posteriormente realizar análises através de dashboards. Nesta análise específica, focaremos nos gêneros **drama** e **romance**.

## Objetivo da Análise

O objetivo desta análise é explorar a relação entre a duração dos filmes e séries e sua qualidade, medida através das notas e popularidade (número de votos) dos títulos. A análise será focada em produções dos gêneros drama e romance, e pretende responder as seguintes questões:

### Tempo de Duração e Qualidade dos Títulos

1. **Filmes/séries de maior duração tendem a receber notas mais altas?**
   - Investigaremos se há uma correlação positiva entre a duração dos títulos e suas avaliações médias (notas).
   
2. **Há uma duração ideal para filmes de romance e drama, com base na nota média e no número de votos?**
   - A análise buscará identificar se existe uma faixa de duração onde os títulos atingem as melhores avaliações e maior número de votos.

3. **Qual o tempo médio de duração dos filmes e séries que receberam as melhores avaliações?**
   - Nesta questão, será calculado o tempo médio de duração dos títulos que estão no topo da lista de avaliações, focando nos que receberam as melhores notas.

4. **Os títulos com maiores tempos de duração também são os mais populares, conforme o número de votos?**
   - Além das notas, será verificado se filmes e séries com maior duração também são os mais populares, usando o número de votos como métrica de popularidade.

## Metodologia

A metodologia usada para responder às questões acima será dividida em três etapas principais:

1. **Ingestão de Dados**
   - Serão utilizados dois conjuntos de dados:
     - Arquivos CSV contendo informações detalhadas sobre filmes e séries, incluindo tempo de duração, gênero, notas, e número de votos.
     - Dados da API do TMDB para complementar as informações com detalhes adicionais, como notas de avaliações e popularidade no TMDB.
   
2. **Armazenamento**
   - Os dados serão armazenados em um Data Lake, usando o Amazon S3 para gerenciar os arquivos CSV e API. A camada bruta armazenará os dados conforme sua origem, enquanto a camada refinada será utilizada para padronizar e organizar as informações para análise.

3. **Processamento e Análise**
   - Os dados serão processados utilizando frameworks como Apache Spark para aplicar transformações e agregações. As principais métricas extraídas incluem:
     - Duração média dos filmes/séries por nota.
     - Correlação entre duração e nota/número de votos.
     - Popularidade com base no número de votos.
   
4. **Consumo dos Dados**
   - Dashboards analíticos serão criados para apresentar os resultados finais. Ferramentas como Amazon QuickSight ou Power BI podem ser usadas para criar visualizações que respondam às perguntas propostas.

