# Simulação de Evacuação de Emergência com Autômatos Celulares

Projeto desenvolvido para o estudo e simulação de dinâmica de pedestres em situações de evacuação forçada (como a saída de um cinema, teatro ou palco de show) utilizando o modelo computacional de **Autômatos Celulares Bidimensionais**.

## Objetivo

O principal objetivo deste projeto é demonstrar o conceito de **comportamento emergente**. Através de regras locais simples de movimentação e fatores de pânico individuais, o sistema reproduz fenômenos coletivos complexos macroscópicos da vida real, como:
* **Efeito Funil (Gargalo):** O estrangulamento do fluxo nas proximidades das saídas de emergência.
* **Aglomeração Volumosa (Compressão de Massa):** Formação de um bloco denso e semicircular de pessoas se espremendo nas portas devido à impaciência e pressão de grupo, em detrimento de uma fila organizada.
* **Retenção por Bloqueio Dinâmico:** A redução da vazão de saída causada pela tentativa síncrona de múltiplos indivíduos ocuparem o mesmo espaço sob estresse.

## Tecnologias Utilizadas

* **Python 3**
* **NumPy:** Para manipulação eficiente da matriz bidimensional (grade do ambiente).
* **Matplotlib:** Para a renderização visual da simulação em tempo real e geração dos gráficos estáticos de escoamento.

## Dinâmica e Regras do Autômato

* **Espaço:** Uma grade bidimensional de $45 \times 60$ que modela o layout do ambiente (paredes estruturais, corredores e blocos de assentos fixos).
* **Vizinhança:** Vizinhança de Moore (8 direções possíveis de movimento).
* **Campo de Distâncias (Mapeamento):** Um algoritmo de busca em largura (BFS/Flood Fill) calcula previamente a rota ideal teórica de qualquer ponto da sala até a saída mais próxima.
* **Mecânica de Pânico e Alta Densidade:**
  * **Fator de Hesitação:** Existe uma probabilidade fixa de o pedestre travar momentaneamente por estresse.
  * **Egoísmo e Pressão:** Ao se aproximar da saída, se a célula à frente estiver ocupada, o pedestre tenta passos diagonais ou laterais agressivos para preencher lacunas, gerando a compressão visual da massa vermelha colada na porta verde.
  * **Resolução de Conflitos:** Quando múltiplos indivíduos disputam a saída simultaneamente, o sistema gera uma taxa aleatória de retenção física, simulando o empurra-empurra que atrasa a evacuação fluida.

## Como Executar o Projeto

### Pré-requisitos
Certifique-se de ter o Python 3 instalado em sua máquina. Em seguida, instale as dependências necessárias rodando:

```bash
pip install numpy matplotlib
```

### Execução
Clone este repositório ou baixe o arquivo fonte, navegue até a pasta do projeto pelo terminal e execute:
```bash
python evacuacao_emergencia.py
```

## Resultados Esperados
Ao rodar o script, o simulador exibirá duas janelas sequenciais:

1 - Animação Interativa: Um mapa dinâmico onde os pontos vermelhos (pedestres) se movem de forma desorganizada e compacta em direção às saídas (blocos verdes), contornando as poltronas (blocos marrons). É possível visualizar nitidamente a formação do grande montante volumoso e denso nas portas.

2 - Gráfico de Rendimento: Uma curva que plota o número acumulado de pessoas salvas em função do tempo (iterações), evidenciando analiticamente a desaceleração provocada pelo gargalo de alta densidade física.
