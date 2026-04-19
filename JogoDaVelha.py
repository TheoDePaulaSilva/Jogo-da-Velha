posicoes = ['', '', '', '', '', '', '', '', '']

def Tabuleiro():
    print(f'''
      {posicoes[0]} | {posicoes[1]} | {posicoes[2]}
    ----------
      {posicoes[3]} | {posicoes[4]} | {posicoes[5]}
    ----------
      {posicoes[6]} | {posicoes[7]} | {posicoes[8]}
''')
    
def Jogar():
    jogador = 'X'
    while True:
        Tabuleiro()
        posicao = int(input(f'Jogador {jogador}, escolha uma posição (1-9): ')) - 1
        if posicoes[posicao] == '':
            posicoes[posicao] = jogador
            if VerificarVencedor(jogador):
                Tabuleiro()
                print(f'Parabéns, jogador {jogador} venceu!')
                break
            jogador = 'O' if jogador == 'X' else 'X'
        else:
            print('Posição já ocupada. Tente novamente.')


def VerificarVencedor(jogador):
    vitorias = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  
        [0, 4, 8], [2, 4, 6]              
    ]
    for vitoria in vitorias:
        if posicoes[vitoria[0]] == posicoes[vitoria[1]] == posicoes[vitoria[2]] == jogador:
            return True
    return False

if __name__ == "__main__":
    Jogar()
