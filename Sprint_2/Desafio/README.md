# Projeto de Normalização e Modelo Dimensional de Base de Dados

Este projeto teve como objetivo aplicar as formas normais (1FN, 2FN, 3FN) em uma base de dados existente, organizando os dados de forma mais eficiente e reduzindo redundâncias. Após a normalização, o modelo relacional normalizado foi convertido em um modelo dimensional, mais adequado para análises e relatórios.

## Estrutura do Projeto

O projeto foi desenvolvido em cinco etapas:

### Etapa 1: Normalização para a Segunda Forma Normal (2FN)

Na primeira etapa, a tabela `tb_locacao` foi normalizada da Primeira Forma Normal (1FN) para a Segunda Forma Normal (2FN). Esta etapa envolveu a análise das dependências funcionais e a decomposição da tabela para eliminar redundâncias e dependências parciais.

- **Diagrama Inicial**: O diagrama inicial do banco de dados ilustra a estrutura original da tabela `tb_locacao`.

![Diagrama Inicial](etapa-1/diagrama_inicial.png)

- **Script SQL**: O script `etapa-1/2FN.sql` foi criado para executar a normalização, dividindo a tabela original em tabelas menores e eliminando as redundâncias.
- **Diagrama 2FN**: O diagrama resultante após a normalização para 2FN mostra a nova estrutura do banco de dados.

![Diagrama 2FN](etapa-1/2FN.png)

- **Entrega**: Para mais detalhes sobre a execução e a metodologia desta etapa, consulte `etapa-1/entrega.txt`.

### Etapa 2: Normalização para a Terceira Forma Normal (3FN)

Na segunda etapa, o banco de dados foi normalizado para a Terceira Forma Normal (3FN). O objetivo foi eliminar quaisquer dependências transitivas que ainda existiam após a normalização para a 2FN, garantindo que todos os atributos não-chave dependessem apenas da chave primária.

- **Script SQL**: O script `etapa-2/normalizacao_3FN.sql` foi utilizado para realizar a normalização para a 3FN, reorganizando as tabelas de acordo com as novas dependências identificadas.
- **Diagrama 3FN**: O diagrama resultante após a normalização para 3FN ilustra a estrutura refinada do banco de dados.

![Diagrama 3FN](etapa-2/normalizada.png)

- **Entrega**: Detalhes adicionais sobre o processo e as decisões tomadas nesta etapa podem ser encontrados em `etapa-2/entrega.txt`.

### Etapa 3: Transformação para o Modelo Dimensional

Na terceira etapa, o banco de dados foi transformado para um modelo dimensional. Esta transformação foi feita para otimizar a estrutura do banco de dados para análises e relatórios, facilitando a consulta e a agregação de dados.

- **Script SQL**: O script `etapa-3/dimensional.sql` foi utilizado para criar o modelo dimensional, que organiza os dados em tabelas de fato e tabelas de dimensão.
- **Diagrama Dimensional**: O diagrama resultante mostra a nova estrutura do banco de dados otimizada para análises.

![Diagrama Dimensional](etapa-3/dimensional.png)

- **Entrega**: Informações detalhadas sobre a criação do modelo dimensional estão documentadas em `etapa-3/entrega.txt`.

### Etapa 4: Inserção de Dados no Modelo Dimensional

Na quarta e última etapa, os dados da tabela original foram inseridos nas tabelas do modelo dimensional criado na etapa anterior. Isso envolveu a migração e transformação dos dados para se adequarem à nova estrutura.

- **Script SQL**: O script `etapa-4/insercao_dados.sql` foi utilizado para inserir os dados no modelo dimensional, garantindo que a informação estivesse corretamente distribuída entre as tabelas de fato e de dimensão.
- **Entrega**: Para detalhes adicionais sobre o processo de inserção de dados e as considerações finais, consulte `etapa-4/entrega.txt`.

### Etapa 5: Criação de Views para Análise de Dados

Na quinta etapa, foram criadas diversas views no banco de dados para facilitar a análise e extração de informações relevantes. Essas views permitem a visualização de dados agregados e oferecem suporte a relatórios analíticos.

- **Script SQL**: O script `etapa-5/views.sql` foi utilizado para criar as views, que incluem:
  - `vw_total_gasto_cliente`: Mostra o total de diárias e o valor total pago por cada cliente.
  - `vw_locacoes_por_mes`: Apresenta a quantidade de locações realizadas em cada mês.
  - `vw_locacoes_por_vendedor`: Apresenta o total de locações realizadas por cada vendedor.
  - `vw_clientes_mais_frequentes`: Lista os clientes que mais realizaram locações.
  - `vw_media_km_por_ano_carro`: Apresenta a média de quilometragem por ano de fabricação dos carros.
- **Entrega**: Informações detalhadas sobre a criação das views e seus benefícios estão documentadas em `etapa-5/entrega.txt`.

## Como Configurar e Testar o Banco de Dados

### Pré-requisitos

- SQLite3 instalado em seu sistema.

### Passos para Reproduzir o Projeto

1. **Etapa 1: Normalização para 2FN**
   - Execute o script `etapa-1/2FN.sql` para gerar a versão normalizada para 2FN.
   - Verifique o diagrama resultante em `etapa-1/2FN.png`.

2. **Etapa 2: Normalização para 3FN**
   - Execute o script `etapa-2/normalizacao_3FN.sql` para gerar a versão normalizada para 3FN.
   - Verifique o diagrama resultante em `etapa-2/normalizada.png`.

3. **Etapa 3: Transformação para Modelo Dimensional**
   - Execute o script `etapa-3/dimensional.sql` para criar o modelo dimensional.
   - Verifique o diagrama resultante em `etapa-3/dimensional.png`.

4. **Etapa 4: Inserção de Dados**
   - Execute o script `etapa-4/insercao_dados.sql` para inserir os dados no banco de dados dimensional criado na etapa 3.

## Entregas

O projeto é dividido em várias etapas de desenvolvimento. Para mais informações sobre cada etapa, consulte os arquivos de entrega correspondentes nos links abaixo:

1. [Etapa I](etapa-1/entrega.txt)
2. [Etapa II](etapa-2/entrega.txt)
3. [Etapa III](etapa-3/entrega.txt)
4. [Etapa IV](etapa-4/entrega.txt)
5. [Etapa V](etapa-5/entrega.txt)
