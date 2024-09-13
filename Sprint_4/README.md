<div style="text-align: justify;">

# Exercícios

Foram desenvolvidos e aplicados conceitos de programação funcional através de 7 exercícios em Python. Esses exercícios estão organizados na pasta `exercicios`, onde cada script aborda um aspecto específico da programação funcional.

### Estrutura dos Exercícios

- **estudantes.csv:** Um arquivo CSV utilizado em alguns dos exercícios para leitura e processamento de dados dos estudantes.
- **ex1.py a ex7.py:** Cada um desses scripts representa um exercício que explora diferentes conceitos de programação funcional, como:
  - Uso de funções lambda.
  - Manipulação de listas e dicionários com map, filter, e reduce.
  - Composição de funções e encadeamento de operações.

### Como Executar

Para executar qualquer um dos exercícios, basta navegar até a pasta `exercicios` e rodar o script desejado com o Python:

```bash
python exN.py
```

Substitua `N` pelo número do exercício que deseja executar (1 a 7).

Esses exercícios são fundamentais para o desenvolvimento de habilidades em programação funcional, complementando o conhecimento adquirido durante a sprint.

## Evidências

Durante o desenvolvimento do desafio de Docker, foram geradas várias evidências para documentar o progresso e os resultados obtidos em cada etapa. Abaixo estão as evidências correspondentes a cada uma das etapas do projeto:

### Etapa 1: Construção de uma Imagem Docker

- **Erro na Construção da Imagem**

  Durante a construção inicial da imagem Docker, foi encontrado o seguinte erro, relacionado à falta de um argumento obrigatório no comando `docker buildx build`.

  ![Erro na Construção da Imagem](evidencias/1_build_erro.png)

- **Construção Bem-Sucedida**

  Após a correção do comando, a imagem Docker foi construída com sucesso, conforme mostrado na captura abaixo:

  ![Construção Bem-Sucedida](evidencias/1_build_ok.png)

- **Execução do Script `carguru.py`**

  Após a construção da imagem, o script `carguru.py` foi executado dentro do container. Abaixo está a saída gerada pelo comando `sudo docker run carguru-image`:

  ![Execução do Script](evidencias/1_executando.png)

- **Containers Terminados**

  A captura de tela abaixo mostra a lista de containers, incluindo aqueles que já foram executados e estão parados, utilizando o comando `docker ps -a`:

  ![Containers Terminados](evidencias/1_conteiners_terminados.png)

- **Verificação dos Arquivos no Container**

  Foi verificado que os arquivos estavam presentes e acessíveis dentro do container, e o script `carguru.py` foi executado corretamente, conforme mostrado abaixo:

  ![Verificação dos Arquivos no Container](evidencias/1_verif_app.png)

### Etapa 2: Reutilização de Containers Docker

- **Reinicialização do Container Parado**

  O container foi reiniciado utilizando o comando `docker start`, e seu status foi verificado com o comando `docker ps`, como mostrado na captura de tela abaixo:

  ![Reinicialização do Container Parado](evidencias/2_start.png)

- **Visualização dos Logs**

  Os logs do container foram visualizados para confirmar sua execução correta:

  ![Visualização dos Logs](evidencias/2_log.png)

### Etapa 3: Execução de um Container Interativo

- **Execução do Script Interativo**

  O script Python foi executado interativamente dentro do container, gerando hashes SHA-1 a partir das entradas fornecidas. A captura de tela abaixo mostra o processo:

  ![Execução do Script Interativo](evidencias/3_execução.png)

- **Containers Parados Após a Execução**

  Após a execução interativa, a lista de containers parados foi visualizada, confirmando que o container foi finalizado corretamente:

  ![Containers Parados](evidencias/3_status_terminado.png)

### Exercícios de Programação Funcional

As evidências geradas durante a execução dos exercícios de programação funcional também foram registradas:

- **[ex_1.png a ex_7.png](evidencias/exercicios/):** Capturas de tela das saídas geradas por cada um dos 7 exercícios desenvolvidos para aplicar conceitos de programação funcional em Python. Essas imagens mostram os resultados esperados e confirmam o funcionamento correto de cada exercício.

# Certificados

## Python 3 - Curso Completo do Básico ao Avançado

Certificado obtido na plataforma Udemy, abrangendo conceitos básicos a avançados em Python.

![Python 3 - Curso Completo do Básico ao Avançado](certificados/Python3-Curso_Completo_do_Basico_ao_Avancado.jpg)

## Estatística Descritiva com Python

Certificado obtido na plataforma Udemy, com o curso de Estatística Descritiva, com foco em suas aplicações na área de Data Science e Inteligência Artificial, utilizando a linguagem de programação Python para testar e aplicar conceitos estatísticos de forma prática e acessível.

![Estatística Descritiva com Python](certificados/Estatistica_Descritiva_com_Python.jpg)

## Data & Analytics com AWS

Certificado obtido pelo curso de Data & Analytics com AWS, por concluir a trilha e desafio da Sprint 4.

![Data & Analytics com AWS - Sprint 4](certificados/Data&Analytics-PB-AWS-Novo-4-10.jpg)

## AWS Partner: Credenciamento (Técnico) 

Certificado obtido na plataforma AWS SkillBuilder, abrangendo conhecimento técnico fundamental no console sobre computação em nuvem da AWS, infraestrutura global, serviços, soluções e segurança. O curso ensina os parceiros a projetar uma solução arquitetônica básica usando serviços da AWS de computação, armazenamento, redes, banco de dados, segurança e automação de infraestrutura.

[Acesse o certificado](certificados/AWS_Partner-Credenciamento_(Técnico).pdf)

## AWS Technical Essentials/Fundamentos Técnicos da AWS (Português)

Certificado obtido na plataforma AWS SkillBuilder, apresenta as soluções comuns e os produtos essenciais da AWS. O curso abrange os conceitos fundamentais da AWS relacionados a computação, banco de dados, armazenamento, rede, monitoramento e segurança.

[Acesse o certificado](certificados/Fundamentos_Técnicos_da_AWS.pdf)

</div>
