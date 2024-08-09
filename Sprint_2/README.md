<!-- 
# Instruções

Neste arquivo você irá apresentar suas entregas da Sprint corrente. Observe que existem 4 diretórios no exemplo: **exercícios**, **certificados** e **evidências**.

 - O diretório **exercícios** corresponde ao local onde você irá adicionar o código-fonte das atividades de codificação da Sprint, quando houver.
 - O diretório **evidências** você pode utilizar para adicionar imagens demonstrando a execução/resultados de atividades, quando necessário.
 - O diretório **certificados** é o local onde você irá armazenar os certificados dos cursos solicitados durante a sprint. O nome de cada certificado de corresponder ao título do curso.
 - O diretório **desafio** é o local onde você irá armazenar a resolução do que se pede no desafio, todos recursos que você considerar importante deverá está dentro desse diretório.

Utilize o arquivo README.md da Sprint para organizar todas as suas entregas. Faça referência aos arquivos de código-fonte. Evite colocar código diretamente no Markdown pois dificulta nossa avaliação. -->

<!-- 
# Exercícios


1. ...
[Resposta Ex1.](exercicios/ex1.txt)


2. ...
[Resposta Ex2.](exercicios/ex2.txt) -->

<div style="text-align: justify;">

# Desafio


O desafio dessa Sprint consiste em processar e gerar relatórios de vendas usando scripts Bash. Para isso, foi necessário criar um script executável que realiza tarefas como a criação de diretórios, cópia e renomeação de arquivos, geração de relatórios, compressão de arquivos e limpeza de arquivos desnecessários. Além disso, o script foi agendado para execução automática diária usando crontab, e um segundo script foi criado para consolidar os relatórios gerados após várias execuções.

Você pode acessar o README do desafio na subpasta `Desafio` usando o link abaixo:


- [README do Desafio](Desafio/README.md)




# Evidências

Ao desenvolver o desafio, dividi o trabalho em etapas para mostrar o progresso e as mudanças no código ao longo do desenvolvimento. Abaixo estão as evidências das diferentes fases do desenvolvimento:

## Etapa 1

- **Código de Ordenação**

  ![Código de Ordenação](evidencias/codigo-sort.png)
  *Print de trecho do código onde eu tinha ordenado a coluna de datas e pego a data mais antiga e mais recente. Essa abordagem foi modificada posteriormente.*

- **Relatório Inicial**

  ![Relatório Etapa 1](evidencias/relatorio-etapa-1.png)
  *Print do relatório gerado por execução manual no dia 1.*

- **Execução Manual do Script**

  ![Execução Manual do Script](evidencias/etapa1_linha_comando_todos.png)
  *Print do comando com execução manual do script `processamento_de_vendas.sh` rodando três vezes com diferentes arquivos CSV.*

## Etapa 2

- **Crontab - Edição**

  ![Crontab - Edição](evidencias/cron-etapa2.png)
  *Print do texto na aba de edição do `crontab` para agendamento do script `processamento_de_vendas.sh` para o horário do desafio e para um horário próximo para testes.*

- **Crontab - Listagem**

  ![Crontab - Listagem](evidencias/cron-l-etapa2.png)
  *Print do crontab após o comando `crontab -l`, mostrando os horários agendados para o script.*

- **Logs - Erro de Crontab**

  ![Logs - Erro de Crontab](evidencias/log_etapa-2.png)
  *Print do log ao tentar usar `crontab`, mostrando erro devido ao uso de caminhos relativos.*

- **Execução por Linha de Comando**

  ![Execução por Linha de Comando](evidencias/execucao-por-linha-de-comando.png)
  *Execução por linha de comando na etapa para verificar o funcionamento do script após mover os arquivos para uma nova pasta.*

## Etapa 3

- **Crontab - Edição**

  ![Crontab - Edição Etapa 3](evidencias/cron-etapa-3.png)
  *Print do crontab após o comando `crontab -l` para verificar a configuração do horário de execução para a etapa 3.*

- **Relatório de Execução Manual**

  ![Relatório Execução Manual](evidencias/relatorio_execucao_manual_csv2.png)
  *Print do relatório gerado após executar manualmente o script `processamento_de_vendas.sh` com `dados_de_venda_1.csv`.*

- **Logs de Execução Manual**

  ![Logs Execução Manual](evidencias/logs_execucao_manual_csv2.png)
  *Print do log gerado após executar manualmente o script `processamento_de_vendas.sh` com `dados_de_venda_1.csv`.*

- **Log de Agendamento no Primeiro Dia**

  ![Log Agendamento Dia 1](evidencias/log_agendamento_dia1.png)
  *Print do log após execução agendada para as 15:27 no primeiro dia.*

- **Relatório do Primeiro Dia Agendado**

  ![Relatório Dia 1 Agendado](evidencias/relatorio_dia1_agendado.png)
  *Print do relatório de saída após execução agendada para as 15:27 no primeiro dia.*

- **Log de Execução Após Três Dias**

  ![Log Dia 3](evidencias/log_dia3.png)
  *Logs após três dias de execução agendada, incluindo execuções de teste em outros horários.*

## Etapa Final

- **Erro no Relatório Final**

  ![Erro Relatório Final](evidencias/erro_relatório_final.png)
  *Print do comando da execução do script `consolidador_de_processamento_de_vendas.sh` que deu erro devido ao caminho absoluto.*

- **Criação do Relatório Final**

  ![Criação Relatório Final](evidencias/criacao_relatorio_final.png)
  *Print do comando da execução do script `consolidador_de_processamento_de_vendas.sh` após modificação para considerar o local onde o script está localizado.*




# Certificados

## Data & Analytics com AWS
Certificado obtido pelo curso de Data & Analytics com AWS, por concluir a trilah e desafio da Sprint 1.

![Data & Analytics com AWS](certificados/Data_Analytics_PB_AWS_Novo_1_10.jpg)

## Git e GitHub do básico ao avançado
Certificado obtido na plataforma Udemy, cobrindo desde conceitos básicos até avançados sobre Git e GitHub, incluindo controle de versão e colaboração em projetos.

![Git e GitHub do básico ao avançado](certificados/Git_e_GitHub_do_basico_ao_avancado.jpg)

## Linux para Desenvolvedores
Certificado obtido na plataforma Udemy, voltado para desenvolvedores, cobrindo tópicos essenciais sobre o sistema operacional Linux e suas aplicações no desenvolvimento de software.

![Linux para Desenvolvedores](certificados/Linux_para_Desenvolvedores.jpg)


</div>
