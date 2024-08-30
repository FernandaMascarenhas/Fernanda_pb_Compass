# Desafio de Análise de Dados com Pandas, Matplotlib e Seaborn

## Descrição

Este desafio visa realizar uma análise detalhada de um dataset de aplicativos, utilizando as bibliotecas Pandas, Matplotlib e Seaborn para manipulação e visualização de dados. O objetivo é limpar o dataset, analisar informações e criar visualizações que revelem insights sobre os aplicativos.

## Instalação

Certifique-se de ter as bibliotecas necessárias instaladas. Caso ainda não tenha, você pode instalá-las utilizando pip:

```bash
pip install pandas matplotlib seaborn
```

- Pandas: Biblioteca para manipulação e análise de dados.
- Matplotlib: Biblioteca para criação de gráficos e visualizações.
- Seaborn: Biblioteca para gráficos estatísticos, utilizada para o gráfico de dispersão.

## Etapas de Desenvolvimento

### Etapa I: Limpeza Inicial

1. **Leitura do Dataset**:
   - O arquivo CSV foi lido utilizando o Pandas.

2. **Remoção de Linhas Duplicadas**:
   - Linhas duplicadas foram identificadas e removidas para garantir a integridade dos dados.

3. **Salvamento do DataFrame Limpo**:
   - O DataFrame limpo foi salvo em um novo arquivo CSV para garantir que os dados limpos estejam disponíveis para as próximas etapas.

### Etapa II: Top 5 Apps por Número de Instalações

1. **Limpeza da Coluna `Installs`**:
   - A coluna `Installs` estava no formato `object` devido a caracteres não numéricos como vírgulas e o símbolo `+`.
   - Os caracteres foram removidos e a coluna foi convertida para numérico.

2. **Identificação dos Top 5 Apps**:
   - O DataFrame foi ordenado pela coluna `Installs` em ordem decrescente.
   - Os 5 aplicativos com o maior número de instalações foram selecionados.

3. **Criação do Gráfico de Barras**:
   - Um gráfico de barras foi criado para visualizar os 5 aplicativos com o maior número de instalações.

### Etapa III: Distribuição das Categorias de Apps

1. **Contagem de Categorias**:
   - A frequência de cada categoria na coluna `Category` foi calculada.

2. **Criação do Gráfico de Pizza**:
   - Um gráfico de pizza foi criado para mostrar a distribuição das categorias de aplicativos.

3. **Problema e Solução**:
   - Foi identificado que categorias menores se sobrepunham no gráfico.
   - Foi implementado um agrupamento das categorias menores em uma categoria "Outros" para melhorar a visualização.

### Etapa IV: App Mais Caro

1. **Limpeza da Coluna `Price`**:
   - A coluna `Price` continha o símbolo de dólar, o que impediu a conversão direta para numérico.
   - O símbolo foi removido e a coluna foi convertida para float.

2. **Identificação do App Mais Caro**:
   - O aplicativo com o maior valor na coluna `Price` foi identificado.

3. **Exibição do Resultado**:
   - As informações do aplicativo mais caro foram exibidas, incluindo o nome, categoria e preço.

### Etapa V: Aplicativos Classificados como 'Mature 17+'

1. **Filtragem dos Aplicativos**:
   - Foi feito um filtro para contar quantos aplicativos são classificados como 'Mature 17+'.

2. **Exibição do Resultado**:
   - O número total de aplicativos classificados como 'Mature 17+' foi exibido.

### Etapa VI: Top 10 Apps por Número de Reviews

1. **Conversão da Coluna `Reviews`**:
   - A coluna `Reviews` foi convertida para numérico.

2. **Identificação dos Top 10 Apps**:
   - O DataFrame foi ordenado pela coluna `Reviews` em ordem decrescente.
   - Os 10 aplicativos com o maior número de reviews foram selecionados.

3. **Exibição do Resultado**:
   - As informações dos top 10 aplicativos com o maior número de reviews foram exibidas.

### Etapa VII: Cálculos Adicionais

1. **Top 5 Categorias com Maior Número de Apps**:
   - O número de aplicativos em cada categoria foi contado.
   - As 5 categorias com o maior número de aplicativos foram identificadas e exibidas em formato de lista e valor.

2. **Número de Aplicativos por Faixa Etária**:
   - O número de aplicativos para cada faixa etária foi contado.
   - As contagens foram exibidas em formato de lista e valor.

### Etapa VIII: Gráficos Principais

1. **Gráfico de Linha - Top 5 Categorias com o Maior Número de Aplicativos**:
   - Foi realizado o cálculo do número de aplicativos para cada categoria.
   - As 5 categorias com o maior número de aplicativos foram identificadas e visualizadas em um gráfico de linha para facilitar a comparação entre elas.

2. **Gráfico de Área - Distribuição de Aplicativos por Faixa Etária**:
   - O número de aplicativos foi contabilizado para cada faixa etária.
   - Um gráfico de área foi criado para visualizar a distribuição de aplicativos entre as diferentes faixas etárias, destacando quais faixas possuem mais aplicativos disponíveis.

### Cálculos Extras

1. **Gráfico de Linhas - Atualizações por Mês**:
   - A coluna `Last Updated` foi convertida para datetime.
   - O número de atualizações por mês foi contado e um gráfico de linhas foi criado para mostrar a tendência ao longo dos meses.

2. **Histograma - Distribuição das Classificações dos Apps**:
   - A distribuição das classificações foi calculada.
   - Um histograma foi criado para visualizar a frequência das diferentes classificações.

3. **Gráficos de Dispersão**:
   - **Preço vs. Rating**: Criado para mostrar se aplicativos mais caros tendem a ter melhores ou piores avaliações.
   - **Rating vs. Reviews**: Criado para analisar se aplicativos com mais reviews têm avaliações melhores ou piores.
   - **Rating vs. Installs**: Criado para investigar se aplicativos com mais instalações têm melhores ou piores avaliações.

## Dificuldades Encontradas

- **Installs em Tipo `object`**:
  - A coluna `Installs` continha caracteres não numéricos, como vírgulas e o símbolo `+`, que precisaram ser removidos antes da conversão para numérico.

- **Sobreposição de Categorias Menores**:
  - No gráfico de pizza, categorias menores se sobrepunham. Para resolver isso, categorias menores foram agrupadas em uma categoria "Outros".

- **Coluna `Price` Não Numérica**:
  - A coluna `Price` continha o símbolo de dólar e não estava em formato numérico. O símbolo foi removido e a coluna foi convertida para float.

- **Dados Inválidos**:
  - Foi encontrada uma linha com dados inválidos, como rating maior que 5.0 e valores não numéricos em `Installs` e `Price`. Esses valores causavam erros durante a conversão para numérico e foram tratados para evitar problemas.

## Entregas

O projeto é dividido em várias etapas de desenvolvimento. Para mais informações sobre cada etapa, consulte os arquivos de entrega correspondentes nos links abaixo:

1. [Etapa I](etapa-1/entrega.txt)
2. [Etapa II](etapa-2/entrega.txt)
3. [Etapa III](etapa-3/entrega.txt)
4. [Etapa IV](etapa-4/entrega.txt)
5. [Etapa V](etapa-5/entrega.txt)
6. [Etapa VI](etapa-6/entrega.txt)
7. [Etapa VII](etapa-7/entrega.txt)
8. [Etapa VIII](etapa-8/entrega.txt)
