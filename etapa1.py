print('{:^160}'.format('CAMPEONATO DE JIU JITSU'))

# comçando a luta/ usar o rstrip para tirar os espaços a direita e lstrip a esquerda
atleta1 = input('{:^160}'.format('Digite o nome do atleta:').rstrip())
atleta2 = input('{:^160}'.format('O nome do outro atleta:\n').rstrip())

# descobrir espaçamentos/ o famoso \n
print('Nome do primeiro atleta:{}'.format(atleta1))
print('Nome do segundo atleta:{}\n'.format(atleta2))

# essa parte é destinada aos pontos
atletaponto1 = 0
atletaponto2 = 0
print('PLACAR DE PONTOS:')
print(atleta1, atletaponto1, 'Pontos')
print(atleta2, atletaponto2, 'Pontos \n')

# usar os if else e elif/etapa dos pontos de posiçao
queda = 2
montada = 4
pegadadecostas = 4
raspagem = 2
passagem = 3
# usar match para numerar
move = str(input('Qual atleta realizou a açao?'))
#usar repetiçao para o placar!!!! entao estudar  while novamente
if move == atleta1:
    print('atleta:', atleta1)
else:
    print('atleta:', atleta2)

# estudar o while!!!!

while True:
    pontos = 0
    print('Qual açao foi realizada?\n')
    print(' 1 - Queda.')
    print(' 2 - Pegada de costas.')
    print(' 3 - Raspagem.')
    print(' 4 - Passagem.')
    print(' 5 - Montada.')
    pontuando = int(input('Digite o numero da opçao!'))
    match pontuando:
        case 1:
            pontos = queda
            print(move, 'Recebeu', queda, 'Pontos!\n')

        case 2:
            pontos = pegadadecostas
            print(move, 'Recebeu', pegadadecostas, 'Pontos!\n')

        case 3:
            pontos = raspagem
            print(move, 'Recebeu', raspagem, 'Pontos!\n')

        case 4:
            pontos = passagem
            print(move, 'Recebeu', passagem, 'Pontos!\n')

        case 5:
            pontos = montada
            print(move, 'Recebeu', montada, 'Pontos!\n')
        case _:
            print('Opçao inválida!')
    if move == atleta1:
        atletaponto1 += pontos
    elif move == atleta2:
         atletaponto2 += pontos

    print('Atleta:', atleta1,'Recebeu', atletaponto1, 'Pontos!')
    print('Atleta:', atleta2, 'Recebeu', atletaponto2, 'Pontos!')
    continuar = input('Deseja continuar?[s],[n]\n')
    if continuar=='n':
        if atletaponto1 > atletaponto2:
            print(atleta1,'ganhou do',atleta2,'por',atletaponto1,'Pontos!\n')
        elif atletaponto2 > atletaponto1:
            print(atleta2,'ganhou do',atleta1,'por',atletaponto2,'Pontos!\n')
        else:
            print('Empate')
        #colocar o ganhador e o total de pontos
        break
    move = str(input('Qual atleta realizou a açao?'))



    # descobrir como aparecer o input atleta!!
