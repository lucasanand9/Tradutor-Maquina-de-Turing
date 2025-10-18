## Trabalho Prático - Teoria da Computação
Trabalho da aula de Teoria da Computação, da Universidade Estadual de Santa Catarina (UDESC), feito por Lucas Anand Mazotti Ferretti e Giovanna Cabral De Souza Guedes.

# Objetivo
O objetivo deste trabalho é implementar a simulação entre modelos de Máquina de Turing, especificamente a conversão entre uma máquina do modelo Sipser e uma com fita duplamente infinita. Além disso, o código da máquina segue o modelo do site: http://morphett.info/turing/turing.html

# Funcionalidades
Este programa realiza as seguintes ações
* Tradução **Sipser -> Duplamente Infinita:** Usa marcadores como # e @ para conseguir simular o comportamento da fita infinita na máquina de Sipser (infinita apenas para a direita).
* Tradução **Duplamente Infinita -> Sipser:** Usa o marcador # para simular o efeito da "Mola", quando o ponteiro da fita se move para a esquerda da primeira casa da fita.

# Tecnologias
- Python 3.12.3
- Linux Mint 22.1 x86_64 

# Como usar?
1. Baixe o arquivo `TradutorMT.py`
2. Na mesma paste em que o `TradutorMT.py` estiver, crie um novo arquvio chamado `maquinaDeTuring.in`.
3. No inicio do arquivo `maquinaDeTuring.in` defina se a máquina é do tipo Sipser, colocando ";S" na primeira linha, ou uma duplamente infinita, colocando ";I" na primeira linha. Após essa configuração inicial, pode colocar o código da máquina no estilo `<current state> <current symbol> <new symbol> <direction> <new state>` para cada estado.
4. Abra o terminal do linux, na pasta onde estão os arquivos `TradutorMT.py` e `maquinaDeTuring.in`, e digite o comando `python3 TradutorMT.py`.
5. O programa vai criar um novo arquivo, `saida.out`. Nesse arquivo vai estar o código da Máquina de Turing equivalente à outra máquina.

