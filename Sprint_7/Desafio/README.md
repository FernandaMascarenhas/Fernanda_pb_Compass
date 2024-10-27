# Desafio de Coleta e Armazenamento de Dados de Filmes e Séries

Este repositório documenta um desafio de coleta e armazenamento de dados que envolve a extração de IDs de filmes e séries, a requisição de informações detalhadas a uma API e o armazenamento dos dados em JSON no Amazon S3. O desafio foi dividido em três etapas, cada uma adicionando camadas de funcionalidade e modularidade ao projeto. Abaixo estão descritas as três etapas do desafio, bem como os links para os relatórios detalhados de cada uma.

## Estrutura do Desafio

### Etapa 1: Preparação do Ambiente e Extração de IDs do IMDb

Na primeira etapa, o foco foi a preparação inicial do ambiente de desenvolvimento e a extração dos IDs do IMDb a partir de arquivos CSV.

#### Principais Atividades:
- Criação de arquivos CSV contendo IDs do IMDb de filmes e séries.
- Desenvolvimento de uma função para carregar os arquivos CSV e extrair os IDs presentes na coluna `id`.

#### Código Principal:
A função `extract_imdb_ids` carrega o CSV e verifica a presença da coluna `id`. Caso a coluna não seja encontrada, uma exceção é lançada.

#### Relatório Etapa 1:
[Relatório Etapa 1](./etapa-1/entrega.txt)

---

### Etapa 2: Requisição de Dados da API TMDB

Na segunda etapa, desenvolvemos a lógica para realizar requisições à API do TMDB com os IDs extraídos, coletando dados detalhados sobre os filmes e séries.

#### Principais Atividades:
- Configuração do ambiente para autenticação com a API do TMDB.
- Implementação de uma função para realizar requisições usando os IDs do IMDb e coletar dados em lotes.
- Implementação de lógica para limitar a quantidade de registros e o tamanho dos lotes, com o objetivo de manter o desempenho da aplicação e evitar restrições da API.

#### Código Principal:
A função `fetch_tmdb_data` realiza requisições usando os IDs do IMDb e armazena os dados em lotes, de acordo com limites pré-definidos de tamanho e quantidade de registros.

#### Relatório Etapa 2:
[Relatório Etapa 2](./etapa-2/entrega.txt)

---

### Etapa 3: Integração com Amazon S3 e Organização com Layers na AWS Lambda

Na terceira e última etapa, implementamos o uso de uma *layer* na função Lambda para modularizar as dependências e adicionamos a funcionalidade de upload para o S3, organizando os dados de filmes e séries em pastas estruturadas.

#### Principais Atividades:
- Criação de uma *layer* para a função Lambda contendo as dependências necessárias, facilitando a manutenção e reduzindo o tamanho do pacote principal.
- Configuração da função Lambda para fazer download dos arquivos CSV a partir do S3, processá-los, requisitar dados à API do TMDB e armazenar as informações em lotes JSON no S3.
- Estruturação dos dados no S3 com pastas baseadas na data de execução, para facilitar a organização e futuras análises.

#### Código Principal:
A função `lambda_handler` executa o fluxo completo: baixa arquivos CSV do S3, extrai IDs, faz requisições à API, armazena os dados em lotes JSON e envia os arquivos para o S3.

#### Relatório Etapa 3:
[Relatório Etapa 3](./etapa-3/entrega.txt)

---

## Estrutura do Código

Abaixo está uma visão geral dos principais arquivos e funções utilizados no desafio:

- **`extract_imdb_ids`**: Extrai os IDs do IMDb de arquivos CSV, verificando a presença da coluna `id`.
- **`fetch_tmdb_data`**: Faz requisições à API do TMDB com IDs do IMDb e armazena os dados em lotes JSON.
- **`upload_to_s3`**: Envia os lotes JSON para um bucket S3 em pastas estruturadas por data.
- **`lambda_handler`**: Função principal da Lambda que coordena o download dos arquivos CSV, a extração de IDs, as requisições à API e o upload dos resultados para o S3.

## Como Executar o Projeto

1. **Configuração das Dependências**:  
   As dependências principais são gerenciadas por uma camada AWS Lambda, que deve incluir as bibliotecas `pandas`, `boto3`, `requests`, `json`, e `botocore.exceptions`.
   
2. **Variáveis de Ambiente**:  
   Configure as variáveis de ambiente no console da AWS Lambda para o acesso à API do TMDB (`TMDB_KEY`) e o nome do bucket S3 (`BUCKET_NAME`).
   
3. **Estrutura de Arquivos no S3**:  
   Coloque os arquivos CSV dos filmes e séries no bucket S3, conforme os seguintes caminhos:
   - `Raw/Local/CSV/Movies/AAAA/MM/DD/movies_filtrado2.csv`
   - `Raw/Local/CSV/Series/AAAA/MM/DD/series_filtrado2.csv`

4. **Execução da Função Lambda**:  
   A função Lambda pode ser acionada manualmente ou configurada para ser executada em intervalos programados. A função irá:
   - Fazer download dos arquivos CSV,
   - Extrair os IDs do IMDb,
   - Consultar a API do TMDB com esses IDs,
   - Armazenar os dados no bucket S3 em arquivos JSON organizados.

## Links para Relatórios das Etapas

- [Relatório Etapa 1](./etapa-1/entrega.txt)
- [Relatório Etapa 2](./etapa-2/entrega.txt)
- [Relatório Etapa 3](./etapa-3/entrega.txt)
