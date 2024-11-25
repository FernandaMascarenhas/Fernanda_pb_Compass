# **Evidências**

Nesta seção, apresento as evidências do processo de desenvolvimento e execução do desafio. As imagens ilustram as etapas realizadas no Colab, AWS Glue e Amazon Athena, demonstrando o fluxo de trabalho desde a configuração inicial até a validação dos dados processados.

---

### **Configuração Inicial no Colab**

Comecei o desenvolvimento no Google Colab, configurando o ambiente para executar o script Python que processaria os dados das fontes armazenadas na Trusted Zone e os transformaria para a Refined Zone. 

Na imagem abaixo, vemos a configuração inicial do ambiente, que incluiu a instalação das dependências necessárias, conexão com o S3 e o ajuste de parâmetros para a execução do código. Essa etapa foi essencial para garantir que o pipeline funcionasse de forma eficiente.

![Configuração Inicial no Colab](evidencias/colab_configuracao_inicial.png)

---

### **Criação da Dimensão Duração**

Após a configuração, passei à criação das tabelas de dimensão. Abaixo está um exemplo do processamento da **dimensão duração**, que categoriza os filmes e séries em faixas como "curta", "média" e "longa". 

Na imagem, podemos observar a construção do DataFrame contendo os dados refinados, onde foram aplicadas regras específicas para classificar os títulos. Este é um passo importante para estruturar as análises futuras.

![Dimensão Duração no Colab](evidencias/colab_dim_duracao.png)

---

### **Join entre Dados das Fontes**

Para consolidar os dados, realizei um *inner join* entre as tabelas extraídas da Trusted Zone, combinando informações baseadas no título e no ano de lançamento. Esse processo foi crucial para integrar dados que estavam separados nas fontes originais (CSV e JSON).

A imagem a seguir mostra os resultados do *join*, onde os registros foram combinados corretamente, garantindo que os dados fossem unificados antes de serem enviados para a Refined Zone.

![Inner Join no Colab](evidencias/colab_inner.png)

---

### **Execução do Script no AWS Glue**

Com o código validado no Colab, implementei e executei o script no AWS Glue. Essa ferramenta permitiu processar os dados em larga escala, otimizando a transformação e salvando os resultados diretamente na Refined Zone.

Na imagem, vemos o monitoramento do job no Glue, com o status indicando uma execução bem-sucedida. Essa etapa foi essencial para garantir que os dados estivessem disponíveis para consulta no Athena.

![Execução do Glue](evidencias/glue_run.png)

---

### **Visualização no Amazon Athena**

Após o processamento no AWS Glue, validei os dados carregados na Refined Zone utilizando o Amazon Athena. As tabelas de dimensão e a tabela fato foram carregadas corretamente, permitindo consultas SQL para análise e validação.

#### **Dimensão Duração**
A imagem abaixo mostra os resultados da consulta para a dimensão duração, confirmando que os dados foram categorizados adequadamente conforme o modelo multidimensional.

![Dimensão Duração no Athena](evidencias/athena_dim_duracao.png)

---

#### **Dimensão Notas**
A dimensão de notas consolida as avaliações médias e o total de votos de filmes e séries. Na consulta abaixo, podemos observar a organização dos dados de forma estruturada e pronta para análise.

![Dimensão Notas no Athena](evidencias/athena_dim_notas.png)

---

#### **Dimensão Tempo**
A dimensão de tempo fornece informações sobre as datas relevantes dos títulos, como ano de lançamento e duração. A consulta no Athena confirma que os dados foram processados corretamente e estão disponíveis para exploração.

![Dimensão Tempo no Athena](evidencias/athena_dim_tempo.png)

---

#### **Tabela Fato de Filmes**
Por fim, validei a tabela fato de filmes, que integra métricas e dimensões para permitir análises detalhadas. Na consulta, observamos que os dados foram combinados corretamente, consolidando informações como duração, popularidade e avaliação.

![Tabela Fato de Filmes no Athena](evidencias/athena_fato_movies.png)

---

Essas evidências demonstram que todas as etapas do processo foram concluídas com sucesso, desde a configuração inicial no Colab até a validação final no Athena.



# Certificados

## Data & Analytics com AWS

Certificado obtido pelo curso de Data & Analytics com AWS, por concluir a trilha e desafio da Sprint 9.

![Data & Analytics com AWS - Sprint 9](certificados/Data&Analytics-PB-AWS-Novo-9-10.jpg)


