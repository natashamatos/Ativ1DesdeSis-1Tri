# menu de opções usando o terminal
#1) Desenvolva a possibilidade do usuário escolher a dificuldade por meio de um menu de opções. Crie os níveis fácil, médio e difícil, 
#configurando as variáveis conforme preferir. (1,5 pontos)
#2) Adicione no dicas no jogo, informando se o número sorteado é maior ou menor que o chute do usuário. (1,0 ponto)


print("Fácil - Opção 1")
print("Médio - Opção 2")
print("Difícil - Opção 3")

opcao = int(input("Digite a opção desejada (1 a 3)"))

if opcao == 1:
    print("Selecionado opção Fácil")
    sorteio_max = 3
    tentativas_max = 3
elif opcao == 2:
    print("Selecionado opção Médio")
    sorteio_max = 6
    tentativas_max = 3
elif opcao == 3:
    print("Selecionado opção Difícil")
    sorteio_max = 10
    tentativas_max = 2
else:
    print("Opção inválida, selecionado fácil ou difícil automáticamente")
    sorteio_max = 10
    tentativas_max = 2

import random
# Configurações do jogo
tentativas = 1
errou = True
numero = random.randint(0,sorteio_max)

while (tentativas <= tentativas_max):
    print("Tentativa:", tentativas)
    chute = int(input("Digite o seu chute (0 a 10):"))
    if chute == numero:
        print("Parabéns, você é o bonzão mesmo")
        errou = False
        break
    else:
        if chute < numero:
            print("Errou, o número secreto é MAIOR que o seu chute.")
        else:
            print("Errou, o número secreto é MENOR que o seu chute.")
    tentativas = tentativas + 1
    
if errou == True:
    print("O número sorteado era:", numero) # mostra p quem errou
print("### FIM DO JOGO ###")

    