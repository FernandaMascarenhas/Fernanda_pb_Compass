# Desafio AWS S3 Select com Python e Boto3

## Descrição do Desafio

O desafio consiste em manipular arquivos CSV ou JSON armazenados no **Amazon S3** utilizando a biblioteca **Boto3** e manipulando os dados com **Pandas**. O objetivo é realizar operações de filtragem, agregação e transformação de dados, seguindo as condições especificadas no desafio. 

Inicialmente, o desafio focava em utilizar o **S3 Select** para fazer consultas SQL diretamente nos arquivos armazenados no S3. Contudo, a partir da **Etapa 2**, a abordagem foi modificada para trabalhar diretamente com **Python** e **Pandas** para processar os dados.

### Etapas do Desafio

1. **Escolha do Arquivo no Portal de Dados Públicos**:
   - O arquivo CSV **pos-graduacao.csv** foi selecionado no portal de dados públicos do Governo Brasileiro ([dados.gov.br](http://dados.gov.br)). Esse arquivo contém informações detalhadas sobre programas de pós-graduação no Brasil.

2. **Carregamento do Arquivo no S3**:
   - Na **Etapa 1**, foi criado um bucket no S3 utilizando **Boto3**, e o arquivo CSV foi carregado com sucesso.
   
3. **Processamento dos Dados**:
   - Um script Python foi desenvolvido para acessar o arquivo CSV diretamente no S3, carregando-o como um **DataFrame** com a biblioteca **Pandas** para realizar operações de filtragem e agregação.
   
4. **Operações Realizadas**:
   - **Etapa 1**: O foco foi na filtragem de dados utilizando pelo menos dois operadores lógicos.
   - **Etapa 2**: Além do upload do arquivo para o S3, foi criada uma cláusula que filtra os dados com operadores lógicos.
   - **Etapa 3**: Funções de agregação foram desenvolvidas para calcular a média e a contagem de programas por área de conhecimento e região.
   - **Etapa 4**: Uma função condicional foi implementada para criar novas colunas com base em condições.
   - **Etapa 5**: Funções de conversão de tipos e manipulação de datas foram adicionadas ao código.
   - **Etapa 6**: O desafio foi finalizado, realizando o upload dos resultados processados de volta ao S3 como arquivos CSV.

## Ferramentas Utilizadas

- **Python**: Linguagem de programação usada para processar os dados.
- **Boto3**: Biblioteca para interagir com o AWS S3.
- **Pandas**: Biblioteca de análise de dados, usada para manipular os DataFrames.
- **Amazon S3**: Serviço de armazenamento em nuvem para os arquivos.

## Como Rodar o Código

### Pré-requisitos

- Conta AWS com acesso ao serviço S3.
- **Python 3.8+** instalado.
- Bibliotecas necessárias: `boto3`, `pandas`.

### Passo a Passo

1. **Instale as dependências**:
   ```bash
   pip install boto3 pandas
   ```

2. **Configuração do AWS CLI** (caso necessário):
   Se você ainda não configurou o AWS CLI, siga o comando:
   ```bash
   aws configure
   ```
   Insira suas credenciais de acesso à AWS.

3. **Rodar o Script**:
   Após configurar o ambiente, rode o script para processar o arquivo CSV:
   ```bash
   python processar_dados.py
   ```

4. **Verificação dos Resultados**:
   Os resultados processados serão salvos em formato CSV no bucket S3 especificado. Você pode verificar os arquivos gerados diretamente no seu console AWS.

## Estrutura do Código

- **Carregamento do CSV do S3**: O arquivo CSV é acessado diretamente no bucket do S3 e carregado como um DataFrame utilizando **Pandas**.
- **Filtragem com Operadores Lógicos**: A função `filtrar_programas` aplica filtros para selecionar programas de pós-graduação iniciados após 2010, que estão em funcionamento e atendem a determinadas condições (instituições públicas e sigla que começa com "U").
- **Agregação**: A função `agregar_dados` calcula a média de anos de existência dos programas e a contagem total de programas por área de conhecimento e região.
- **Funções Condicional, de Conversão e de Data**: Implementadas para criar uma nova coluna com base em uma condição, converter a coluna de datas para o formato correto e calcular a diferença de tempo entre a data de situação do programa e a data atual.
- **Upload dos Resultados para o S3**: Após o processamento, os DataFrames gerados são salvos e enviados de volta ao bucket S3 como arquivos CSV.

## Referência dos Relatórios de Entrega

### 1. [Relatório da Etapa 1](etapa-1/entrega.txt):
- Descreve a escolha do arquivo e o processo de resolução do desafio inicial, que se modifica a partir da etapa 2.
  
### 2. [Relatório da Etapa 2](etapa-2/entrega.txt):
- Explica a mudança de abordagem do S3 Select para processamento com Python e a aplicação dos primeiros filtros com operadores lógicos, Descreve o processode upload para o S3 e a implementação de uma cláusula que filtra dados usando operadores lógicos.

### 3. [Relatório da Etapa 3](etapa-3/entrega.txt):
- Descreve a implementação das funções de agregação e os cálculos de média e contagem dos programas.

### 4. [Relatório da Etapa 4](etapa-4/entrega.txt):
- Detalha a criação de funções condicionais para manipulação de colunas com base em condições específicas.

### 5. [Relatório da Etapa 5](etapa-5/entrega.txt):
- Descreve as funções de conversão de tipo e manipulação de datas, além de ajustar os campos de tempo de existência.

### 6. [Relatório da Etapa Final](etapa-6/entrega.txt):
- Relata a finalização do desafio, com o envio dos arquivos processados para o S3. Além disso, detalha como cada requisito do desafio foi cumprido e as conclusões sobre o projeto.

## Conclusão

Este desafio proporcionou uma experiência prática com manipulação de dados no **Amazon S3** utilizando **Python**, **Boto3**, e **Pandas**. A abordagem foi alterada no meio do processo para usar código Python diretamente para maior controle e flexibilidade nas transformações de dados, permitindo o cumprimento de todos os requisitos do desafio.

Com as etapas finalizadas, todas as operações de filtragem, agregação e transformação foram aplicadas com sucesso, e os resultados foram enviados de volta ao S3.