<div style="text-align: justify;">

# Exercícios

## Descrição

Este projeto consiste na resolução de 25 exercícios em Python da plataforma Udemy e 5 etapas de exercícios relacionados a ETL (Extract-Transform-Load), utilizando Python para manipulação e processamento de dados. O objetivo principal é aplicar e reforçar conceitos de programação e ETL, realizando as tarefas sem o uso de bibliotecas como Pandas, NumPy ou CSV, e sim, utilizando apenas a manipulação direta de arquivos e strings em Python.

## Exercícios Udemy

### Descrição

Os 25 exercícios resolvidos abordam uma variedade de tópicos em Python, como estruturas de controle, manipulação de listas, strings, funções e outros conceitos fundamentais. Cada exercício foi resolvido em um arquivo `.py` separado.

### Evidências de Sucesso

Para cada exercício, um print de tela foi gerado após a execução correta do código. Estes prints estão disponíveis na pasta `evidencias/Udemy`, onde você pode encontrar a confirmação visual do sucesso de cada exercício.

### Dificuldades

Durante a resolução dos exercícios, alguns desafios foram enfrentados, como:

- **Exercício 6**: Inicialmente houve um erro de lógica que foi corrigido após uma revisão da abordagem. O print `ex6_inicial.png` mostra o erro, e `ex6.png` mostra a solução correta.

- **Exercício 13**: Um erro inicial por ter o '\n' como padrão no print foi corrigido, conforme evidenciado pelos prints `ex13_erro_inicial.png` e `ex13.png`.

## Exercícios de ETL

### Descrição

Os exercícios de ETL envolvem a manipulação e extração de dados do arquivo `actors.csv`, realizando transformações conforme orientações específicas para cada etapa. As respostas de cada etapa foram armazenadas em arquivos `.txt` separados.

### Etapas

#### **Etapa 1**: Identificação do Ator com o Maior Número de Filmes

- Foi extraído o ator/atriz com a maior quantidade de filmes, utilizando a coluna `Number of movies` do arquivo `actors.csv`.

#### **Etapa 2**: Cálculo da Média da Receita Bruta dos Principais Filmes

- Foi calculada a média da receita bruta (`Gross`) dos filmes, considerando todos os atores no dataset.

#### **Etapa 3**: Ator com a Maior Média de Receita Bruta por Filme

- Identificação do ator com a maior média de receita bruta por filme, utilizando a coluna `Average per Movie`.

#### **Etapa 4**: Contagem de Aparições de Filmes de Maior Receita

- A coluna `#1 Movie`, que contém os filmes de maior bilheteria, foi analisada para contar quantas vezes cada filme aparece no dataset. Os resultados foram ordenados de forma decrescente e agrupados por nome do filme.

#### **Etapa 5**: Ordenação dos Atores pela Receita Bruta de Seus Filmes

- Os atores foram listados em ordem decrescente com base na receita total bruta de seus filmes, conforme a coluna `Total Gross`.

### Evidências de Sucesso

Prints de tela que demonstram o sucesso de cada etapa foram salvos na pasta `evidencias/ELT`. Por exemplo, `etapa-2.png` mostra o resultado da segunda etapa com a média calculada corretamente, e `etapa-3.png` apresenta o ator com a maior média de receita bruta por filme.

### Dificuldades

Alguns desafios encontrados durante as etapas de ETL incluem:

- **Etapa 1**: Houve erros iniciais na leitura e manipulação dos dados, como mostra o print `erro_etapa-1.png`, que foram corrigidos após ajustes no código.

- **Etapa 3**: O cálculo da média de receita bruta por filme exigiu uma manipulação cuidadosa dos dados para garantir que a fórmula estivesse correta.

# Evidências

Nesta seção, são apresentadas as evidências visuais que demonstram a resolução de cada uma das etapas do desafio principal. As imagens mostram o processo de análise, identificação de problemas e as soluções aplicadas.

## Etapa 2: Gráfico de Barras - Top 5 Apps por Número de Instalações

Nesta etapa, o objetivo foi criar um gráfico de barras para exibir os cinco aplicativos mais instalados.

- **Verificação do Tipo de Dado**

  Utilizei `df_cleaned.info()` e identifiquei que a coluna "Installs" estava categorizada como `object`, o que impedia a manipulação adequada dos dados.

  ![Installs como Object](evidencias/2_install_object.png)

- **Conversão do Tipo de Dado**

  Converti a coluna "Installs" para o formato numérico para permitir a correta ordenação e manipulação dos dados.

  ![Installs Convertido para Numérico](evidencias/2_install_float.png)

- **Gráfico Inicial com Problema**

  O gráfico inicial apresentou apenas quatro barras, em vez de cinco. O problema foi identificado na etapa de ordenação, onde o nome do App estava sendo utilizado, e o "Google Drive" aparecia repetido.

  ![Gráfico Inicial com 4 Barras](evidencias/2_saida_inicial.png)

- **Correção da Ordenação**

  A solução foi adicionar um identificador único baseado no índice original do DataFrame, garantindo a exibição correta dos cinco principais aplicativos.

  ![Causa do Problema Inicial](evidencias/2_causa_saida_inicial.png)

## Etapa 3: Gráfico de Pizza - Distribuição das Categorias de Apps

Nesta etapa, o desafio foi criar um gráfico de pizza para representar a distribuição das categorias dos aplicativos.

- **Gráfico de Pizza Inicial**

  O gráfico inicial estava muito cheio de categorias, o que dificultava a visualização, pois as categorias menores eram tão pequenas que suas porcentagens se sobrepunham.

  ![Gráfico de Pizza Cheio](evidencias/3_saida_cheia.png)

  **Solução:** As categorias com menor percentual foram agrupadas em uma nova categoria chamada "Outros" para melhorar a legibilidade do gráfico.

## Etapa 4: App Mais Caro do Dataset

Nesta etapa, o objetivo foi identificar o aplicativo mais caro do dataset.

- **Conversão da Coluna de Preços**

  A coluna "Price" foi convertida para formato numérico, removendo o símbolo `$` para permitir a correta comparação dos preços.

  ![Conversão de Preço](evidencias/4_price_float.png)

- **Resultado Final**

  O aplicativo mais caro foi corretamente identificado e exibido no resultado da análise.

  ![Resultado da Etapa 4](evidencias/4_resultado.png)

## Etapa 6: Top 10 Apps por Número de Reviews

Nesta etapa, foi criado um gráfico para exibir os 10 aplicativos com o maior número de reviews.

- **Uso do Head para Top 10**

  O método `head()` foi utilizado para extrair os 10 principais aplicativos por número de reviews. Este método também foi aplicado em outras etapas para seleção dos melhores resultados.

  ![Uso do Head](evidencias/6_uso_head.png)

## Etapa 7: Cálculos Adicionais

Nesta etapa, foram realizados cálculos adicionais sobre o dataset, apresentados tanto em formato de lista quanto de valor.

- **Top 5 Categorias com Maior Número de Aplicativos**

  Foi gerada uma lista com as cinco categorias que possuem o maior número de aplicativos, seguida do valor total de aplicativos em cada categoria.

  ![Top 5 Categorias](evidencias/7_categorias.png)

- **Número de Aplicativos por Faixa Etária**

  Foi criada uma lista que exibe o número de aplicativos disponíveis para cada faixa etária, juntamente com o valor total correspondente.

  ![Número de Aplicativos por Faixa Etária](evidencias/7_idade.png)

## Etapa 8: Gráficos Adicionais Utilizando Matplotlib

Nesta etapa, foram exploradas outras formas gráficas de exibição dos indicadores utilizando a biblioteca matplotlib.

- **Gráfico de Linha - Top 5 Categorias**

  Criação de um gráfico de linha que mostra as cinco categorias com o maior número de aplicativos.

  ![Gráfico de Linha - Top 5 Categorias](evidencias/8_categorias.png)

- **Gráfico de Área - Número de Aplicativos por Faixa Etária**

  Criação de um gráfico de área que exibe o número de aplicativos disponíveis para cada faixa etária.

  ![Gráfico de Área - Número de Aplicativos por Faixa Etária](evidencias/8_idade.png)


# Certificados

## Data & Analytics com AWS
Certificado obtido pelo curso de Data & Analytics com AWS, por concluir a trilha e desafio da Sprint 3.

![Data & Analytics com AWS - Sprint 2](certificados/Data&Analytics-PB-AWS-Novo-3-10.jpg)

## AWS Partner: Cloud Economics
Certificado obtido na plataforma AWS SkillBuilder, abrangendo os aspectos econômicos da nuvem. Parceiros da AWS: Aspectos econômicos da nuvem (Portugues) | AWS Partner: Cloud Economics (Portuguese)

[Acesse o certificado](certificados/Data&Analytics-PB-AWS-Novo-3-10.pdf)



</div>