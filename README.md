# Nome do Jogo

Projeto final da disciplina de Introdução a Algoritmos/Programação, desenvolvido com Python e Pygame.

Este repositório é um template para os grupos da disciplina. A proposta é começar com uma base funcional e evoluir o jogo ao longo do semestre.

## Integrantes do grupo

- Ian da Silva Araújo
- Kauan Silva Varoto dos Santos
- Lucas Fiúza Almeida
- Luiz Augusto Teles Cipriani

## Estrutura do projeto

- `main.py`: ponto de entrada da aplicação.
- `src/`: código-fonte principal do jogo (loop, regras, sprites e dados).
- `assets/`: imagens, fontes e sons.
- `data/`: arquivos persistentes (recorde/ranking).
- `tests/`: testes unitários com `pytest`.
- `docs/`: documentação do projeto, incluindo proposta inicial.
- `src/jogo.py`: contém o loop principal;
- `src/config.py`: guarda configurações como tamanho da tela e cores;
- `src/funcoes.py`: contém funções auxiliares;
- `src/dados.py`: contém funções de leitura e escrita de arquivos;
- `src/fases.py`: contém os dados de cada fase;
- `src/sprites.py`: contém o código para integrar os sprites no jogo;
- `src/cartas.py`: contém o código de lógica das cartas;
- `src/telas.py`: exibição de telas de fase, menu e seleção de fases
## Descrição do jogo

Descreva brevemente a ideia principal do jogo.
O jogador assume o papel de um detetive investigando um crime. Na tela principal, há um conjunto de cartas viradas para baixo, cada uma representando uma evidência, suspeito, arma ou motivo. O jogador vira duas cartas por vez tentando encontrar pares lógicos — por exemplo, um suspeito combinado com seu motivo, ou uma arma combinada com o local do crime. A cada par correto encontrado, uma frase narrativa é revelada, montando aos poucos a história do que aconteceu. Errar uma combinação causa penalidade de tempo. O jogo é dividido em fases com cenários diferentes (mansão, trêm, Londres), cada uma com seu próprio conjunto de cartas e narrativa. Ademais, caso o tempo acabe, o jogador se ele não tiver concluido a história, terá uma derrota.
Exemplo:

> O jogo consiste em controlar um personagem que deve coletar moedas e evitar obstáculos. O jogador ganha pontos ao coletar itens e perde vidas ao colidir com obstáculos. A partida termina quando o tempo acaba ou quando o jogador perde todas as vidas.

## Objetivo do jogador

Explique o que o jogador precisa fazer para vencer ou avançar no jogo.
    Encontrar todos os pares lógicos de evidências antes que o tempo se esgote, revelando assim a solução completa do caso.

Exemplo:

> O objetivo é coletar a maior quantidade possível de itens antes que o tempo acabe, evitando colisões com os obstáculos.

## Regras do jogo

Liste as principais regras do jogo.
- Regra 1: O jogador pode virar duas cartas por vez.
- Regra 2: Um par é correto quando as duas cartas possuem relação lógica (ex: suspeito + motivo).
- Regra 3: Cada par correto revela uma frase da narrativa do caso.
- Regra 4: Cada erro adiciona 10 segundos de penalidade ao cronômetro.
- Regra 5: Cada fase possui um tempo limite para ser concluída.
- Regra 6: Cartas já combinadas corretamente ficam visíveis e bloqueadas.
- Regra 7: O jogador pode ver uma pista no início de cada fase por alguns segundos antes das cartas serem viradas.

Exemplo:

- O jogador se movimenta usando as setas do teclado.
- Cada item coletado aumenta a pontuação.
- Colidir com um obstáculo reduz a quantidade de vidas.
- A partida termina quando o jogador perde todas as vidas ou quando o tempo acaba.

## Controles

Informe as teclas ou comandos utilizados no jogo.

- Tecla/comando: Clique do mouse: virar uma carta
- Tecla/comando: ESC: pausar o jogo / voltar ao menu
- Tecla/comando: ENTER: confirmar seleção em menus

Exemplo:

- Seta para cima: mover para cima
- Seta para baixo: mover para baixo
- Seta para esquerda: mover para esquerda
- Seta para direita: mover para direita
- Espaço: realizar ação
- ESC: sair do jogo

## Como executar o projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/Lucasfiuza08/jogo-Ecos-do-passado.git
cd main.py
pip install pygame
python main.py
```

## Como executar os testes

```bash
python -m pytest
```

## Checklist mínimo para entrega

- Preencher este README com nome final, descrição real, regras e controles do jogo.
- Atualizar `docs/proposta.MD` com a proposta do grupo.
- Garantir que o jogo executa com `python main.py`.
- Garantir que os testes passam com `pytest`.

## Observações para os alunos

- Mantenham o código organizado em módulos pequenos e com responsabilidade clara.
- Comentem partes importantes da lógica, principalmente regras do jogo.
- Registrem decisões técnicas no README do grupo ao longo do desenvolvimento.
