JogadorAtual = 
NumDeJogos = 0
posicoes = [" " for _ in range(9)]

def DefinirJogadores():
    return [input('Insira o nome do jogador X: '), input('Insira o nome do jogador O: ')]

def Tabuleiro():
    print(f'''
      {posicoes[0]} | {posicoes[1]} | {posicoes[2]}
    -------------
      {posicoes[3]} | {posicoes[4]} | {posicoes[5]}
    -------------
      {posicoes[6]} | {posicoes[7]} | {posicoes[8]}
''')

def Jogada():
    while True:
        posicao = input(f'Jogador {JogadorAtual}, escolha uma posição (1-9): ')


Jogadores = DefinirJogadores()
Tabuleiro()
