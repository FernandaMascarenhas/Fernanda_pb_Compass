# Desafio de Data Lake para Filmes e Séries

## Descrição Geral

Este projeto faz parte de um desafio acadêmico de construção de um **Data Lake** para armazenar e processar dados de filmes e séries. A arquitetura completa do desafio inclui as etapas de **Ingestão**, **Armazenamento**, **Processamento** e **Consumo** dos dados. O objetivo é implementar um fluxo de dados robusto e escalável, utilizando diferentes tecnologias e abordagens.

A ingestão será realizada a partir de duas fontes principais:
1. Arquivos CSV contendo dados brutos sobre filmes e séries.
2. Dados extraídos de uma API (TMDB).

O armazenamento dos dados será organizado em camadas, com a primeira camada sendo a **RAW Zone**, onde os dados são armazenados em seu formato original. Nas etapas seguintes, os dados serão processados e transformados em uma estrutura mais organizada e catalogada, permitindo a criação de um modelo dimensional que será utilizado para análises e visualizações.

## Objetivos do Projeto

O desafio consiste em, ao final de todas as etapas, permitir que os dados de filmes e séries possam ser utilizados para análises avançadas, respondendo a perguntas complexas e explorando tendências. O processo é dividido em cinco entregas, e este documento detalha a **Entrega 1**, focada na ingestão de dados brutos no formato CSV para um bucket S3 na AWS.

### Fluxo Geral do Projeto

1. **Ingestão**: Dados de filmes e séries são ingeridos de arquivos CSV e APIs externas.
2. **Armazenamento**: Os dados são organizados em camadas dentro de um bucket S3, começando pela camada RAW (dados não processados).
3. **Processamento**: Os dados são transformados, padronizados e organizados em tabelas para análises.
4. **Consumo**: A última etapa envolve o consumo dos dados por meio de ferramentas de visualização e análises, que irão responder perguntas predefinidas.

---

## Análise do Gênero Romance e Drama: Relação entre Duração e Qualidade dos Títulos

A análise que proponho se concentra em examinar a relação entre a **duração** dos filmes e séries e suas **avaliações** e **popularidade**. Abaixo estão as perguntas que pretendo responder ao longo do projeto:

1. **Filmes/séries de maior duração tendem a receber notas mais altas?**  
   A análise irá buscar correlações entre a duração dos filmes/séries e suas notas médias, para identificar tendências de avaliação.

2. **Existe uma duração ideal para filmes de Romance e Drama, considerando a nota média e o número de votos?**  
   A análise será filtrada para os gêneros Romance e Drama, buscando determinar se existe uma duração "ideal" que maximize as avaliações positivas e a popularidade.

3. **Qual é o tempo médio de duração dos filmes e séries mais bem avaliados?**  
   Será calculada a duração média dos filmes e séries com as melhores avaliações, definindo um padrão de duração para títulos populares.

4. **Os títulos com maiores tempos de duração também são os mais populares, conforme o número de votos?**  
   A análise irá verificar se a duração afeta diretamente a popularidade, medindo o número de votos recebidos por títulos de diferentes durações.

### Metodologia

Para realizar essa análise, utilizarei dados provenientes de:
- **Arquivos CSV**: Contendo informações sobre duração, avaliação e número de votos de filmes e séries.
- **API do TMDB**: Para complementar os dados com informações atualizadas, como nota média e popularidade dos títulos.

A abordagem envolve a ingestão e o armazenamento inicial dos dados no Data Lake, seguido de processamento e organização para permitir a realização da análise proposta.

---

## Entrega 1: Ingestão de Arquivos CSV no S3

### Descrição da Entrega

Nesta primeira entrega, o objetivo principal foi realizar a ingestão dos arquivos CSV de filmes e séries para a **RAW Zone** em um bucket S3. O processo foi automatizado através de um container Docker que executa um código Python responsável pelo upload dos arquivos CSV.

#### Passos Realizados

1. **Implementação do Código Python**: 
   - Desenvolvido um script que lê dois arquivos CSV (`movies.csv` e `series.csv`) sem aplicar filtros nos dados.
   - Utilização da biblioteca `boto3` para enviar os arquivos ao bucket S3, seguindo uma estrutura de pastas definida.
   - A organização dos dados no bucket segue o padrão:
     ```
     s3://<nome-do-bucket>/Raw/Local/CSV/Movies/<ano>/<mês>/<dia>/movies.csv
     s3://<nome-do-bucket>/Raw/Local/CSV/Series/<ano>/<mês>/<dia>/series.csv
     ```

2. **Criação do Container Docker**:
   - Um container Docker foi configurado para executar o código Python. Ele inclui o script e suas dependências (como `boto3`) e faz o mapeamento do diretório local com os arquivos CSV a serem carregados.

3. **Execução Local do Container**:
   - O container foi executado localmente, utilizando variáveis de ambiente para passar as credenciais da AWS necessárias para o upload dos dados.

4. **Verificação no S3**:
   - Após a execução do processo, os arquivos CSV foram carregados no bucket S3, organizados em pastas conforme a data de processamento.

### Como Executar a Entrega 1

Siga os passos abaixo para executar o processo de ingestão de arquivos CSV para o bucket S3 utilizando Docker:

1. **Pré-requisitos**:
   - **Docker**: Certifique-se de que o Docker está instalado e configurado no seu ambiente.
   - **Credenciais AWS**: Você precisará de suas credenciais da AWS (AWS Access Key, Secret Key e Session Token, se aplicável) para fazer upload dos arquivos CSV para o S3.
   - **Bucket S3 Configurado**: Um bucket S3 previamente configurado para armazenar os dados na camada RAW.

2. **Clone o Repositório**:
   - Clone o repositório que contém o código do projeto e os arquivos necessários:
     ```
     git clone <URL-do-repositório>
     ```

3. **Configurar Dockerfile**:
   - O `Dockerfile` já está configurado para instalar as dependências (incluindo `boto3`) e copiar o código Python para o container. Ele também mapeia o diretório local que contém os arquivos CSV.
   
4. **Definir Variáveis de Ambiente**:
   - Defina suas credenciais AWS como variáveis de ambiente para permitir que o código Python se autentique corretamente e faça o upload dos dados:
     ```bash
     export AWS_ACCESS_KEY_ID=<sua-access-key-id>
     export AWS_SECRET_ACCESS_KEY=<sua-secret-access-key>
     export AWS_SESSION_TOKEN=<seu-session-token> # Se aplicável
     ```

5. **Executar o Container**:
   - Utilize o seguinte comando para rodar o container Docker e realizar o upload dos arquivos CSV:
     ```bash
     sudo docker run -v /caminho/para/seus/csv:/app/Desafio/etapa-1 \
     -e AWS_ACCESS_KEY_ID="$AWS_ACCESS_KEY_ID" \
     -e AWS_SECRET_ACCESS_KEY="$AWS_SECRET_ACCESS_KEY" \
     -e AWS_SESSION_TOKEN="$AWS_SESSION_TOKEN" \
     upload-csv-to-s3
     ```

   - O volume mapeia o diretório local com os arquivos CSV para o caminho `/app/Desafio/etapa-1` dentro do container, e o código Python será executado para fazer o upload dos arquivos.

6. **Verificar no S3**:
   - Após a execução, acesse o console da AWS e navegue até o bucket S3 configurado. Verifique se os arquivos `movies.csv` e `series.csv` foram carregados corretamente na seguinte estrutura de diretórios:
     ```
     s3://<nome-do-bucket>/Raw/Local/CSV/Movies/<ano>/<mês>/<dia>/movies.csv
     s3://<nome-do-bucket>/Raw/Local/CSV/Series/<ano>/<mês>/<dia>/series.csv
     ```

---

## Conclusão

A Entrega 1 do desafio foi concluída com sucesso, implementando um processo de ingestão automatizado para carregar arquivos CSV de filmes e séries para o bucket S3 na AWS. A solução utiliza um container Docker para encapsular a lógica de upload, garantindo que o processo seja reproduzível e escalável.

Essa entrega é fundamental, pois estabelece a base do Data Lake na **RAW Zone**, permitindo que os dados brutos sejam armazenados de forma organizada e preparados para as próximas etapas de processamento e análise.


