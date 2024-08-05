# Script de Backup e Relatório de Vendas

Este repositório contém scripts Bash que automatizam o processo de backup e geração de relatórios para um arquivo de vendas. Os scripts executam as seguintes operações:

## Funcionalidades

1. **Criação de Diretórios**:
   - Cria diretórios necessários para armazenar os dados de vendas e backups.

2. **Cópia de Arquivos**:
   - Copia o arquivo de vendas atual para o diretório de backup, incluindo a data atual no nome do arquivo para fácil identificação.

3. **Geração de Relatório**:
   - Cria um relatório detalhado contendo:
     - As datas de primeiro e último registro no arquivo de vendas.
     - A quantidade de produtos únicos vendidos.
     - As primeiras 10 linhas do arquivo de backup para revisão rápida.

4. **Compressão e Limpeza**:
   - Compacta o arquivo de backup em um formato ZIP.
   - Remove os arquivos temporários e desnecessários após a compactação.

## Scripts

### `processamento_de_vendas.sh`

Este script realiza o processo de backup e geração de relatórios para um arquivo de vendas. Ele executa as seguintes operações:

- Criação dos diretórios necessários.
- Cópia do arquivo de vendas para o diretório de backup.
- Geração de um relatório com informações sobre as datas dos registros, quantidade de produtos únicos e primeiras 10 linhas do arquivo.
- Compactação do arquivo de backup e remoção dos arquivos temporários.

### `consolidador_de_processamento_de_vendas.sh`

Após a execução de `processamento_de_vendas.sh`, o script `consolidador_de_processamento_de_vendas.sh` é responsável por consolidar todos os relatórios gerados. Ele realiza as seguintes operações:

- **Consolidação dos Relatórios**:
  - Junta todos os arquivos de relatório gerados nas etapas anteriores (`relatorio.txt`, `relatorio_1.txt`, `relatorio_2.txt`) em um único arquivo chamado `relatorio_final.txt`.

## Estrutura dos Arquivos

- **dados_de_vendas.csv**: Arquivo de entrada com as informações de vendas.
- **vendas/**: Diretório onde os dados de vendas e backups são armazenados.
  - **backup/**: Subdiretório para backups e relatórios.
    - **backup-dados-YYYYMMDD.csv**: Arquivo de backup do dia com data no nome.
    - **backup-dados-YYYYMMDD.zip**: Arquivo ZIP contendo o backup.
    - **relatorio.txt**: Relatório gerado pelo script `processamento_de_vendas.sh`.
    - **relatorio_final.txt**: Relatório consolidado gerado pelo script `consolidador_de_processamento_de_vendas.sh`.

## Como Executar os Scripts

1. **Permissões de Execução**:
   - Assegure-se de que os scripts tenham permissões de execução. No terminal, execute:

     ```bash
     chmod +x processamento_de_vendas.sh
     chmod +x consolidador_de_processamento_de_vendas.sh
     ```

2. **Execução do Script de Processamento de Vendas**:
   - Para rodar o script `processamento_de_vendas.sh`, use o comando:

     ```bash
     bash processamento_de_vendas.sh
     ```

3. **Execução do Script Consolidador**:
   - Após a execução do script de processamento, execute o script `consolidador_de_processamento_de_vendas.sh` para consolidar os relatórios:

     ```bash
     bash consolidador_de_processamento_de_vendas.sh
     ```

## Etapas do Projeto

O projeto é dividido em várias etapas de desenvolvimento. Confira as seguintes etapas para entender o progresso e as entregas:

1. [Etapa I](etapa-1/entrega.txt)
2. [Etapa II](etapa-2/entrega.txt)
3. [Etapa III](etapa-3/entrega.txt)
4. [Etapa IV](etapa-4/entrega.txt)

Para mais informações sobre cada etapa, consulte os arquivos de entrega correspondentes nos links acima.

