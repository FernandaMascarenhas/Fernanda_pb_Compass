# Dashboard de Análise de Filmes e Séries com AWS QuickSight  

## Introdução  

Este README documenta a etapa final do desafio de construção de um **Data Lake** para análise de filmes e séries, utilizando **AWS QuickSight** para criar um dashboard interativo. A análise foca em identificar padrões e tendências relacionados à duração, avaliações e popularidade dos filmes, ajudando a responder perguntas estratégicas sobre o mercado cinematográfico.  

O gênero que me foi atribuído foi Romance e Drama, e o foco da minha análise foi investigar a relação entre duração, qualidade e popularidade das obras.  

## Visualizações Criadas e Observações  

### 1. Gráfico de Barras Empilhadas: `ano_lancamento X faixa_duracao X notas`  
![](../evidencias/graf1.png)  
Embora a diferença nas notas médias entre as categorias seja pequena, a tendência persiste: filmes longos consistentemente obtêm as maiores avaliações médias em todos os anos analisados (2020, 2021 e 2022). Isso pode sugerir que filmes mais longos, possivelmente por terem mais tempo para desenvolver a narrativa e os personagens, são mais bem recebidos pelo público ou crítica.  

### 2. Gráfico de Dispersão: `ano_lancamento X tempo_minutos X notas (alta, media e baixa)`  
![](../evidencias/graf2.png)  
A "duração ideal" para altas notas não mudou significativamente entre 2020, 2021 e 2022. Filmes de duração média continuam sendo os mais bem avaliados, enquanto filmes muito curtos ou muito longos são mais imprevisíveis nas notas.  

### 3. Gráfico de Dispersão: `faixa_duracao X popularidade X notas`  
![](../evidencias/graf3.png)  
Filmes curtos apresentam maior variabilidade nas notas, mas concentram-se em baixa popularidade, indicando que, mesmo quando bem avaliados, raramente são populares. Filmes de duração média são os mais representados e demonstram maior equilíbrio entre notas e popularidade, incluindo os poucos filmes altamente populares. Já os longos, apesar de geralmente apresentarem notas altas, não exibem popularidade proporcionalmente elevada, sugerindo que a duração prolongada pode atrair boas avaliações, mas não garante ampla aceitação ou alcance. Assim, filmes de duração média têm maior chance de combinar avaliações positivas com popularidade.  

### 4. Gráfico de Linhas: `ano_lancamento X faixa_duracao X quantidade_de_filmes`  
![](../evidencias/graf4.png)  
Há uma redução na produção de filmes curtos e um aumento na produção de filmes longos ao longo do período. Filmes de duração média permanecem como os mais populares, mas apresentam uma leve queda de 2021 para 2022.  

### 5. Gráfico de Linhas: `mes_lancamento X faixa_duracao X notas`  
![](../evidencias/graf5.png)  
Filmes longos se destacam com altas avaliações em março e outubro (6.74 e 6.72), sugerindo lançamentos estratégicos. Filmes médios têm desempenho estável, com pico em dezembro (6.05), enquanto filmes curtos enfrentam maior rejeição, com média de 3.8 em maio. No final do ano, todas as categorias convergem em qualidade, refletindo lançamentos mais consistentes.  

### 6. Histogramas: Frequência de Notas por `faixa_duracao`  
![](../evidencias/graf6.png)  
Os filmes de duração média são os mais frequentes em todas as faixas de avaliação, especialmente na categoria 6-8, onde a maior parte das produções está concentrada, indicando sua ampla aceitação. Já os filmes longos, embora menos frequentes, ganham destaque nas avaliações mais altas, sugerindo maior qualidade percebida. Por outro lado, os filmes curtos têm dificuldades em alcançar notas elevadas, ficando concentrados majoritariamente na faixa 4-6, o que reforça um padrão de menor impacto junto ao público. Filmes com notas extremamente altas (8-10) são raros, independentemente da duração, mostrando que alcançar excelência é um desafio em qualquer formato.  

### 7. Gráfico de Barras: `total_votos X popularidade` com categorias de `faixa_duracao`  
![](../evidencias/graf7.png)  
Os filmes longos se destacam como a categoria mais votada, especialmente na faixa de avaliação de 4 a 6, onde ultrapassam 5.68 mil votos, além de manterem presença significativa em 6 a 8 e até em 8 a 10. Já os filmes médios equilibram sua popularidade entre as faixas de 4 a 8, com volumes expressivos de 4.17 mil votos (4-6) e 4.2 mil votos (6-8), embora não alcancem tanto as faixas mais altas. Em contrapartida, os filmes curtos apresentam um desempenho fraco em todas as faixas, com seu maior número de votos, 0.67 mil, concentrado na faixa de 6 a 8. Esses dados mostram que filmes longos e médios atendem melhor às preferências do público, enquanto os curtos lutam para obter relevância.  
