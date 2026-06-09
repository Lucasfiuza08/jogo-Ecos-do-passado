# Proposta Inicial do Jogo

Este documento deve ser preenchido pelo grupo na Semana 1 do projeto.

A proposta deve apresentar uma ideia simples, clara e viável para ser desenvolvida com Python e Pygame dentro do prazo disponível.

## 1. Nome provisório do jogo

Nome do jogo:
    Ecos do Passado

Exemplo:

> Corrida dos Obstáculos

## 2. Integrantes do grupo

Liste os integrantes do grupo.

- Nome 1: Ian da Silva Araújo
- Nome 2: Kauan Silva Varoto dos Santos
- Nome 3: Lucas Fiúza Almeida
- Nome 4: Luiz Augusto Teles Cipriani

## 3. Tipo de jogo

Indique o tipo de jogo que será desenvolvido.

Exemplos:

- jogo de desviar de obstáculos;
- jogo de coleta de itens;
- labirinto simples;
- jogo de perguntas e respostas;
- jogo de memória;
- Pong;
- Snake;
- Breakout;
- nave desviando de meteoros;
- corrida simples com obstáculos;
- jogo de clique rápido;
- jogo de sobrevivência simples.

Tipo escolhido pelo grupo:

> Jogo de memória

## 4. Descrição geral do jogo

Explique, em poucas linhas, como o jogo funcionará.

Procure responder:

- O que aparece na tela?
- O que o jogador controla?
- O que o jogador precisa fazer?
- Quais desafios aparecem durante a partida?

Descrição:

> O jogador assume o papel de um detetive investigando um crime. Na tela principal, há um conjunto de cartas viradas para baixo, cada uma representando uma evidência, suspeito, arma ou motivo. O jogador vira duas cartas por vez tentando encontrar pares lógicos — por exemplo, um suspeito combinado com seu motivo, ou uma arma combinada com o local do crime. A cada par correto encontrado, uma frase narrativa é revelada, montando aos poucos a história do que aconteceu. Errar uma combinação causa penalidade de tempo. O jogo é dividido em fases com cenários diferentes (mansão, porto, laboratório), cada uma com seu próprio conjunto de cartas e narrativa. Ademais, caso o tempo acabe, o jogador se ele não tiver concluido a história, terá uma derrota.

## 5. Objetivo do jogador

Explique qual é o objetivo principal do jogador.

Exemplos:

- coletar o maior número possível de itens;
- sobreviver pelo maior tempo possível;
- chegar até o final do labirinto;
- acertar alvos;
- responder perguntas corretamente;
- evitar obstáculos;
- quebrar todos os blocos.

Objetivo:

> Encontrar todos os pares lógicos de evidências antes que o tempo se esgote, revelando assim a solução completa do caso.

## 6. Regras principais

Liste as principais regras do jogo.

Exemplo:

- O jogador começa com 3 vidas.
- Cada moeda coletada vale 10 pontos.
- Cada colisão com obstáculo remove 1 vida.
- A partida termina quando as vidas chegam a zero.
- O jogador vence se alcançar 100 pontos.

Regras do grupo:

- Regra 1: O jogador pode virar duas cartas por vez.
- Regra 2: Um par é correto quando as duas cartas possuem relação lógica (ex: suspeito + motivo).
- Regra 3: Cada par correto revela uma frase da narrativa do caso.
- Regra 4: Cada erro adiciona 10 segundos de penalidade ao cronômetro.
- Regra 5: Cada fase possui um tempo limite para ser concluída.
- Regra 6: Cartas já combinadas corretamente ficam visíveis e bloqueadas.
- Regra 7: O jogador pode ver uma pista no início de cada fase por alguns segundos antes das cartas serem viradas.

## 7. Condição de vitória

Explique como o jogador vence ou conclui o jogo.

Exemplos:

- atingir determinada pontuação;
- chegar ao final da fase;
- sobreviver até o tempo acabar;
- responder uma quantidade mínima de perguntas;
- quebrar todos os blocos.

Condição de vitória:

> O jogador vence a fase quando encontra todos os pares corretos dentro do tempo limite. Após concluir todas as fases, o caso é considerado resolvido e o jogador é direcionado para a tela de conclusão com o resumo narrativo do crime.

## 8. Condição de derrota ou encerramento

Explique como o jogador perde ou quando a partida termina.

Exemplos:

- perder todas as vidas;
- acabar o tempo;
- colidir com determinado obstáculo;
- errar muitas perguntas;
- deixar a bola cair, no caso de Breakout ou Pong.

Condição de derrota ou encerramento:

> Acabar o tempo determinado.

## 9. Elementos previstos no jogo

Descreva os principais elementos que farão parte do jogo.

## Jogador ou elemento principal

Exemplo:

> Um personagem controlado pelas setas do teclado.

Descrição:

> O detetive é representado por um cursor controlado pelo mouse e por seu personagem pensando do lado da tela. O jogador clica nas cartas para virá-las.

## Obstáculos, inimigos ou desafios

Exemplo:

> Obstáculos aparecem em posições aleatórias e devem ser evitados.

Descrição:

> O principal desafio é o cronômetro regressivo. Cada erro na combinação de pares adiciona penalidade de tempo. Nas fases mais avançadas, o número de cartas aumenta, tornando a memorização mais difícil com o tempo levemente reduzido.

## Itens, alvos ou objetos de interação

Exemplo:

> Moedas aparecem na tela e aumentam a pontuação quando coletadas.

Descrição:

> As cartas são os objetos centrais de interação. Cada carta exibe uma ilustração e um texto curto (ex: "Mordecai — mordomo"). Ao combinar corretamente dois pares, uma frase narrativa é desbloqueada na lateral da tela.

## Pontuação, vidas, tempo ou progresso

Exemplo:

> O jogador começa com 3 vidas e ganha 10 pontos por item coletado.

Descrição:

> O desempenho é medido pelo tempo total gasto e pelo número de erros cometidos. Ao final, o jogo calcula uma pontuação baseada nesses dois fatores e registra no ranking. Não há sistema de vidas — o único recurso é o tempo.

## 10. Controles previstos

Informe os comandos que serão utilizados pelo jogador.

Exemplo:

- Seta para cima: mover para cima
- Seta para baixo: mover para baixo
- Seta para esquerda: mover para esquerda
- Seta para direita: mover para direita
- Espaço: realizar ação
- ESC: sair do jogo

Controles do grupo:

- Tecla/comando: Clique do mouse: virar uma carta
- Tecla/comando: ESC: pausar o jogo / voltar ao menu
- Tecla/comando: ENTER: confirmar seleção em menus

## 11. Organização inicial do código

Explique como o grupo pretende organizar o código.

Exemplo:

- `main.py`: inicia o jogo;
- `src/jogo.py`: contém o loop principal;
- `src/config.py`: guarda configurações como tamanho da tela e cores;
- `src/funcoes.py`: contém funções auxiliares;
- `src/dados.py`: contém funções de leitura e escrita de arquivos.

Organização planejada:

> main.py: inicia o jogo e gerencia as telas (menu, jogo, fim de jogo); scr/jogo.py: contém o loop principal da partida; scr/cartas.py: lógica de embaralhamento, exibição e verificação de pares; scr/fases.py: define os conjuntos de pares e narrativas de cada fase; src/ranking.py: funções de leitura e escrita do ranking em arquivo; src/config.py: constantes de configuração (tamanho da tela, cores, tempo por fase).



## 12. Recursos externos previstos

Informe se o grupo pretende utilizar imagens, sons, fontes, tutoriais ou códigos externos.

Exemplo:

- imagens obtidas de banco gratuito;
- sons gratuitos;
- tutorial usado apenas como referência;
- fonte personalizada.

Recursos previstos:

> Imagens de cartas e cenários obtidas de bancos de imagens gratuitos; Fonte personalizada para o tema de detetive; Sons de virar carta e acerto/erro obtidos de bancos gratuitos 

Caso não pretenda utilizar recursos externos, escreva:

> Não pretendemos utilizar recursos externos.

## 13. Principais dificuldades esperadas

Liste as dificuldades que o grupo acredita que poderá enfrentar.

Exemplos:

- movimentação do jogador;
- colisão entre objetos;
- controle de tempo;
- criação do ranking;
- organização do código;
- uso do GitHub;
- testes;
- exibição de textos na tela.

Dificuldades previstas:

- Dificuldade 1:  Implementar a lógica de pares lógicos (não idênticos), garantindo que o jogo reconheça corretamente quais cartas formam par.
- Dificuldade 2: Controle do cronômetro com penalidades dinâmicas e exibição em tempo real na tela.
- Dificuldade 3:  Organização e leitura dos dados de fases e narrativas a partir de arquivos externos.

## 14. Escopo mínimo para a entrega final

Descreva qual será a versão mínima aceitável do jogo.

Esta seção é importante para evitar que o grupo escolha uma ideia grande demais.

Exemplo:

> A versão mínima do jogo terá um personagem controlado pelo teclado, obstáculos aparecendo na tela, sistema de vidas, sistema de pontuação e tela de fim de jogo.

Escopo mínimo:

> A versão mínima do jogo terá uma fase jogável com 8 pares de cartas, lógica de verificação de pares, cronômetro com penalidade por erro, exibição de frases narrativas ao acertar, tela de vitória e derrota, e ranking salvo em arquivo com nome do jogador, tempo e número de erros.

## 15. Possíveis melhorias, caso haja tempo

Liste funcionalidades extras que o grupo poderá implementar se conseguir concluir o escopo mínimo.

Exemplos:

- tela inicial;
- sons;
- fases;
- aumento de dificuldade;
- ranking;
- animações;
- novos tipos de obstáculos;
- diferentes personagens;
- menu de pausa.

Melhorias possíveis:

- Melhoria 1: Adicionar múltiplas fases com cenários e conjuntos de cartas diferentes (mansão, porto, laboratório).
- Melhoria 2: Tela inicial animada com tema noir e música de fundo.
- Melhoria 3: Sistema de dicas — o jogador pode gastar tempo para revelar brevemente uma carta aleatória não combinada.
- Melhoria 4: Narração textual do caso completo ao vencer todas as fases.
- Melhoria 5: Modo difícil onde cartas já vistas voltam a se esconder após alguns segundos e o tempo menor.