# Relatório da Etapa II

## Descrição

Demonstrar a possibilidade de reutilizar containers Docker parados, reiniciando um container previamente criado na **Etapa 1** e fornecendo evidências da sua reinicialização e execução.

### 1. Listando os Containers Existentes

**Comando executado:**

```bash
sudo docker ps -a
```

**Explicação:**

- O comando `docker ps -a` lista **todos** os containers Docker presentes no sistema, incluindo os que estão em execução e os que estão parados.

**Saída:**

```
CONTAINER ID   IMAGE           COMMAND               CREATED        STATUS                    PORTS     NAMES
ab008f0d8f1a   carguru-image   "/bin/bash"           11 hours ago   Exited (0) 11 hours ago             youthful_almeida
c68c16c0d7ca   carguru-image   "/bin/bash"           11 hours ago   Exited (0) 11 hours ago             inspiring_einstein
377870f938bb   carguru-image   "python carguru.py"   11 hours ago   Exited (0) 11 hours ago             suspicious_turing
7d0804293039   hello-world     "/hello"              6 days ago     Exited (0) 6 days ago               jovial_bose
f6dbdece74c3   hello-world     "/hello"              6 days ago     Exited (0) 6 days ago               kind_dewdney
```

**Análise da saída:**

- **CONTAINER ID**: Identificador único do container.
- **IMAGE**: A imagem Docker utilizada para criar o container.
- **COMMAND**: O comando que o container executa ao iniciar.
- **CREATED**: Quando o container foi criado.
- **STATUS**: O estado atual do container. Neste caso, todos estão parados (`Exited`).
- **NAMES**: Nome atribuído ao container.

Observa-se que o container chamado `inspiring_einstein` (ID `c68c16c0d7ca`) está parado.

### 2. Reiniciando o Container Parado

**Comando executado:**

```bash
sudo docker start inspiring_einstein
```

**Explicação:**

- O comando `docker start` é usado para iniciar um container que está parado.
- Especifiquei o nome do container `inspiring_einstein` para reiniciá-lo.

**Saída:**

```
inspiring_einstein
```

**Análise da saída:**

- O Docker retorna o nome do container que foi iniciado, indicando que o comando foi bem-sucedido.

### 3. Verificando os Containers em Execução

**Comando executado:**

```bash
sudo docker ps
```

**Explicação:**

- O comando `docker ps` lista apenas os containers que estão em execução no momento.
- Isso permite confirmar que o container `inspiring_einstein` está realmente rodando após o comando de start.

**Saída:**

```
CONTAINER ID   IMAGE           COMMAND       CREATED        STATUS         PORTS     NAMES
c68c16c0d7ca   carguru-image   "/bin/bash"   11 hours ago   Up 5 minutes             inspiring_einstein
```

**Análise da saída:**

- O container `inspiring_einstein` agora está com o status `Up 5 minutes`, indicando que está em execução.
- O campo **COMMAND** mostra que o container está executando `/bin/bash`.

### 4. Verificando os Logs do Container

**Comando executado:**

```bash
sudo docker logs inspiring_einstein
```

**Explicação:**

- O comando `docker logs` exibe os logs de saída padrão (stdout) e erro padrão (stderr) do container especificado.
- Isso nos permite ver a saída gerada pelo container desde que foi iniciado.

**Saída:**

```
root@c68c16c0d7ca:/app# exit
exit
```

**Análise da saída:**

- A primeira linha `root@c68c16c0d7ca:/app# exit` indica que foi iniciada uma sessão interativa dentro do container, e o comando `exit` foi digitado.
- A segunda linha `exit` é a confirmação de que o comando `exit` foi executado, encerrando a sessão.
- Isso mostra que, em algum momento anterior, foi acessado o terminal do container e a sessão foi encerrada.

## Conclusão (com Referências às Imagens de Evidência)

- **Reutilização de Containers**: Demonstramos que é possível reutilizar containers Docker parados, reiniciando-os com o comando `docker start` (conforme evidenciado na [imagem de start](../../evidencias/2_start.png)).
- **Evidências da Reinicialização**:
  - O container `inspiring_einstein` foi reiniciado com sucesso.
  - Através do comando `docker ps`, confirmamos que o container está em execução (conforme mostrado na [imagem de logs](../../evidencias/2_log.png)).
  - Os logs indicam que houve interação anterior com o container e que a sessão foi encerrada corretamente.
- **Importância**: Reutilizar containers pode ser útil para manter o estado interno do container, incluindo arquivos modificados ou dados armazenados durante a execução anterior, sem a necessidade de criar novos containers.

### Imagens de Evidência:

1. [Start do Container](../../evidencias/2_start.png)
2. [Verificação de Logs](../../evidencias/2_log.png)
