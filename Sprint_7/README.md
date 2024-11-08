# Exercícios

## Exercício 1: Processamento com Spark

### Resumo

Nesta atividade, desenvolvi um job de processamento utilizando o framework Spark através do Google Colab. O objetivo foi contar a quantidade de ocorrências de cada palavra no arquivo `README.md` do meu repositório.

### Etapas Realizadas

1. **Instalação do Java**: Instalei o Java necessário para rodar o Spark.
2. **Download e Configuração do Apache Spark**: Baixei e configurei o Apache Spark, definindo as variáveis de ambiente apropriadas.
3. **Inicialização do Spark**: Criei uma sessão Spark para processar os dados.
4. **Contagem de Palavras**: Utilizei o RDD (Resilient Distributed Dataset) do Spark para ler o arquivo `README.md`, dividi seu conteúdo em palavras e contei as ocorrências de cada uma delas.

### Resultados

O código foi executado com sucesso, e consegui obter a contagem de palavras do arquivo, o que demonstra a funcionalidade do Spark para processamento de dados.

[Sprint 7](./exercicios/word_counts.txt)


## Exercício 2: ETL com AWS Glue

### Resumo

Neste laboratório, construí um processo de ETL (Extract, Transform and Load) utilizando o serviço AWS Glue. O foco foi ingeri dados de diversas fontes, transformá-los conforme necessário e armazená-los em um ou mais destinos, utilizando formatos diferentes da origem.

### Etapas Realizadas

1. **Criação do Job no Glue**: Utilizei a interface do Glue para criar um job que acessa dados armazenados em um bucket S3.
2. **Execução do Job**: Realizei a execução do job, monitorando o progresso e a performance.
3. **Transformação dos Dados**: Apliquei transformações necessárias aos datasets, garantindo que os dados fossem formatados corretamente para o destino.
4. **Validação dos Resultados**: Após a execução, verifiquei os dados processados para assegurar integridade e consistência.

# Evidências

Ao executar o código do exercício, observei diferentes resultados durante o processo de desenvolvimento e testes, documentados nas imagens a seguir para fornecer uma visão detalhada dos principais processos e desafios encontrados.

## Erro de Autenticação 401 no Teste Local

Durante os primeiros testes locais, um erro 401 foi retornado pela API do TMDB, indicando um problema de autenticação. Esse erro destacou a necessidade de revisar as credenciais e o token de autenticação configurado.

![Evidência 1: Erro de autenticação 401](evidencias/teste_local_erro401.png)

---

## Teste Local Bem-Sucedido

Após corrigir o erro de autenticação, realizei um novo teste local que retornou com sucesso os dados da API do TMDB. Isso confirmou que a autenticação e a configuração dos headers estavam corretas.

![Evidência 2: Teste local com sucesso](evidencias/teste_local_sucesso.png)

---

## Erro de Compatibilidade com NumPy na Lambda

Durante a configuração da função Lambda, foi identificado um erro de compatibilidade com a biblioteca NumPy, causando falhas na execução. Essa falha revelou a necessidade de ajustar a layer para incluir dependências compatíveis.

![Evidência 3: Erro de compatibilidade com NumPy](evidencias/teste_lambda_numpy_erro.png)

---

## Execução da Lambda com Sucesso

Após configurar e ajustar a função Lambda, ela foi executada com sucesso, conforme mostrado na imagem a seguir.

![Evidência 4: Lambda executada com sucesso](evidencias/lambda_sucesso.png)

---

## Verificação do Bucket S3 para Filmes

Após a execução bem-sucedida da Lambda, os arquivos JSON com os dados de filmes foram carregados no bucket S3, confirmando que os dados foram processados corretamente e armazenados na pasta de destino.

![Evidência 5: Dados de filmes no S3](evidencias/s3-movies_apos_lambda_sucesso.png)

---

## Verificação do Bucket S3 para Séries

De maneira semelhante aos dados de filmes, os arquivos JSON com os dados de séries foram enviados para o bucket S3 e armazenados conforme esperado. Esta evidência confirma a execução e o armazenamento adequados da função Lambda.

![Evidência 6: Dados de séries no S3](evidencias/s3-series_apos_lambda_sucesso.png)

---

## Exercícios de Spark e Glue

Além dos testes da Lambda, foram realizados dois exercícios focados nas tecnologias de Spark e Glue. As evidências destes exercícios são apresentadas abaixo:

### Exercício 1: Glue

A primeira imagem documenta a configuração e a execução de um job no AWS Glue, onde as informações do processo de ETL foram extraídas, transformadas e carregadas.

![Evidência 7: Glue - Configuração e execução do job](evidencias/exercicios/glue1.png)

A segunda imagem mostra os resultados da execução do job, confirmando que os dados foram processados e armazenados corretamente.

![Evidência 8: Glue - Resultados da execução do job](evidencias/exercicios/glue2.png)

A terceira imagem apresenta uma visão detalhada do fluxo de trabalho do Glue, destacando as etapas envolvidas no processo ETL.

![Evidência 9: Glue - Fluxo de trabalho do job](evidencias/exercicios/glue3.png)

### Exercício 2: Spark

As duas últimas imagens demonstram a configuração e execução de um exercício de Spark no Google Colab. A primeira imagem mostra a configuração do ambiente Spark.

![Evidência 10: Spark - Configuração no Colab](evidencias/exercicios/spark_configurado_no_colab.png)

A última imagem documenta a execução bem-sucedida de um exercício de Spark, evidenciando que as operações realizadas no DataFrame foram concluídas com sucesso.

![Evidência 11: Spark - Exercício executado no Colab](evidencias/exercicios/spark_exercicio_executado_colab.png)

---

## Principais Dificuldades Encontradas

Durante o desenvolvimento e testes, algumas dificuldades foram enfrentadas:

1. **Erro de Autenticação com a API do TMDB**  
   Nos testes iniciais, surgiram erros 401 (não autorizado) nas requisições para a API do TMDB, o que levou à revisão e ajuste das credenciais e tokens de autenticação.

2. **Compatibilidade de Dependências na Lambda**  
   A execução da função Lambda apresentou problemas de compatibilidade com algumas bibliotecas, como NumPy, exigindo ajustes na layer para incluir dependências compatíveis e evitar falhas.

3. **Limite de Tamanho dos Lotes para o S3**  
   Para otimizar a carga no S3, foi necessário ajustar os tamanhos dos lotes e a frequência das requisições, garantindo que os arquivos JSON ficassem dentro dos limites de tamanho e que o uso da Lambda fosse eficiente.

Essas dificuldades foram superadas com ajustes nas configurações da Lambda, correção das credenciais de autenticação e modificações na lógica de criação e envio de lotes.

# Certificado

## Data & Analytics com AWS

Certificado obtido pelo curso de Data & Analytics com AWS, por concluir a trilha e desafio da Sprint 7.

![Data & Analytics com AWS - Sprint 7](certificados/Data&Analytics-PB-AWS-Novo-7-10.png)
