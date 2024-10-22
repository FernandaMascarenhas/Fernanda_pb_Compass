# Exercícios

Nesta seção, apresento o laboratório "AWS S3", que explora o serviço de hospedagem de conteúdo estático utilizando buckets do Amazon S3. O objetivo principal é aprender a configurar e testar a funcionalidade de hospedagem de sites estáticos no S3. Abaixo estão os passos seguidos durante a execução do laboratório:

1. **Criação de um Bucket**: Configuramos um bucket no S3, onde os arquivos do site serão hospedados. O nome do bucket e a região foram definidos de acordo com as recomendações, e a criação foi realizada utilizando as configurações padrão.

2. **Habilitação de Hospedagem Estática**: Após criar o bucket, habilitamos a opção de hospedagem de site estático. O arquivo principal do site, "index.html", foi configurado como o documento de índice, e uma página de erro personalizada foi criada com o nome "404.html".

3. **Configurações de Bloqueio de Acesso Público**: Para garantir que o site seja acessível ao público, desabilitamos o bloqueio de acesso público do bucket e ajustamos as permissões para permitir leitura pública.

4. **Política de Bucket**: Aplicamos uma política de bucket personalizada, que permite que o conteúdo do site seja acessado por qualquer pessoa na Internet.

5. **Upload dos Arquivos**: Foram enviados os arquivos necessários para o funcionamento do site, incluindo o arquivo de índice "index.html" e o arquivo CSV na pasta "dados", que pode ser baixado diretamente do site.

6. **Configuração de Documentos de Erro**: Criamos e configuramos um arquivo HTML personalizado para ser exibido em caso de erros 404, garantindo uma melhor experiência de navegação para os usuários.

7. **Teste do Endpoint**: Testamos o site gerado acessando o endpoint fornecido pelo Amazon S3, confirmando que a hospedagem estática foi configurada corretamente e que o conteúdo está disponível para acesso público.

Os arquivos de suporte à execução deste exercício estão organizados na seguinte estrutura:

```
├── exercicios
│   ├── 404.html
│   ├── dados
│   │   └── nomes.csv
│   └── index.html
```

Com essas etapas, foi possível concluir o exercício com sucesso, configurando o S3 para servir um site estático com documentos HTML e um arquivo CSV disponível para download.

# Evidências

### Desafio
O desafio envolveu manipular arquivos CSV e JSON armazenados no Amazon S3, utilizando as bibliotecas **Boto3** para interagir com o S3 e **Pandas** para a transformação dos dados. As operações incluíam filtragem, agregação e transformação, inicialmente utilizando o **S3 Select** para consultas SQL e, posteriormente, com **Python** e **Pandas**. Abaixo estão as evidências coletadas durante a execução do desafio:

- **acessa_csv.png**: Captura de tela mostrando a leitura de um arquivo CSV diretamente do bucket S3.
  
  ![Acessando CSV](evidencias/acessa_csv.png)

- **agregacao_condicional.png**: Evidência da aplicação de agregação condicional nos dados utilizando Pandas.

  ![Agregação Condicional](evidencias/agregacao_condicional.png)

- **carregar_csv_bucket.png**: Mostra o processo de upload de arquivos CSV no bucket S3.

  ![Carregar CSV no Bucket](evidencias/carregar_csv_bucket.png)

- **converter_datetime.png**: Conversão de colunas de data e hora para o tipo datetime no Pandas.

  ![Conversão para Datetime](evidencias/converter_datetime.png)

- **dfs_final.png**: Exibição final dos DataFrames manipulados com Pandas após as operações de transformação.

  ![DataFrames Finais](evidencias/dfs_final.png)

- **filtro_2op_logico.png**: Exemplo de aplicação de um filtro com duas condições lógicas em um DataFrame.

  ![Filtro com Operações Lógicas](evidencias/filtro_2op_logico.png)

- **resultado_no_bucket.png**: Resultado final armazenado no bucket S3 após o processamento dos dados.

  ![Resultado no Bucket](evidencias/resultado_no_bucket.png)

### Cloud Quest
O Cloud Quest foi uma série de desafios e atividades interativas realizadas na plataforma AWS, com o objetivo de simular cenários de uso de diferentes serviços da AWS. Abaixo estão as evidências de progresso e conquistas alcançadas:

- **concluido_cloud_quest.png**: Captura de tela que mostra a conclusão do Cloud Quest.

  ![Conclusão do Cloud Quest](evidencias/Cloud_Quest/concluido_cloud_quest.png)

- **emblema_cloud_quest.png**: Emblema recebido ao atingir conquistas dentro do Cloud Quest.

  ![Emblema Cloud Quest](evidencias/Cloud_Quest/emblema_cloud_quest.png)

- **nivel5_cloud_quest.png**: Progresso ao atingir o nível 5 no Cloud Quest.

  ![Nível 5](evidencias/Cloud_Quest/nivel5_cloud_quest.png)

- **nivel12_cloud_quest.png**: Progresso ao atingir o nível 12 no Cloud Quest.

  ![Nível 12](evidencias/Cloud_Quest/nivel12_cloud_quest.png)

- **nivel20_cloud_quest.png**: Progresso ao atingir o nível 20 no Cloud Quest.

  ![Nível 20](evidencias/Cloud_Quest/nivel20_cloud_quest.png)

- **parabens_cloud_quest.png**: Captura de congratulação após alcançar um marco importante no Cloud Quest.

  ![Parabéns Cloud Quest](evidencias/Cloud_Quest/parabens_cloud_quest.png)

#### LAB AWS S3
No laboratório do AWS S3, o objetivo foi criar um bucket no Amazon S3, configurar hospedagem de conteúdo estático e aplicar permissões públicas. Abaixo estão as evidências da execução das etapas desse laboratório:

- **bucket_lab.png**: Bucket criado e configurado para hospedagem de conteúdo estático no Amazon S3.

  ![Bucket Lab](evidencias/exercicio/bucket_lab.png)

- **codigo_lab.png**: Código gerado para configurar o bucket e as permissões no S3.

  ![Código do Lab](evidencias/exercicio/codigo_lab.png)

- **site_estatico.png**: Captura de tela do site estático acessado pelo endpoint do Amazon S3.

  ![Site Estático no S3](evidencias/exercicio/site_estatico.png)

Essas evidências demonstram o progresso e a conclusão das atividades nos três principais projetos: desafio de manipulação de dados com S3 e Pandas, Cloud Quest, e o laboratório AWS S3.

# Certificados

## AWS Cloud Quest: Cloud Practitioner

Certificado obtido no AWS Cloud Quest, focado no desenvolvimento de habilidades práticas em serviços AWS por meio de um ambiente gamificado interativo.

![Emblema de conclusão](certificados/aws-cloud-quest-cloud-practitioner.png)

[Acesse o emblema](https://www.credly.com/badges/ede86726-3324-40ad-ac8c-8f82e514bb61/public_url)

## Curso-padrão de preparação para o exame: AWS Certified Cloud Practitioner

Certificado obtido na plataforma AWS SkillBuilder, com o curso que prepara para o exame AWS Certified Cloud Practitioner (CLF-C02), focando em fundamentos da AWS, modelo de responsabilidade compartilhada, segurança, custos e melhores práticas.

[Acesse o certificado](certificados/Curso-padrão_de_preparação_para_o_exame.pdf)

## Data & Analytics com AWS

Certificado obtido pelo curso de Data & Analytics com AWS, por concluir a trilha e desafio da Sprint 5.

![Data & Analytics com AWS - Sprint 5](certificados/Data&Analytics-PB-AWS-Novo-5-10.jpg)