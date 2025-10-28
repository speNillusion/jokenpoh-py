from Mao import Mao, Gestos
from Jogar import Jogar

jogo = Jogar()


while True:
    try:
        input1 = input("Mao 1, escolha seu gesto (Pedra, Tesoura, Papel): ").strip().lower()
        input2 = input("Mao 2, escolha seu gesto (Pedra, Tesoura, Papel): ").strip().lower()

        mao1 = Mao(Gestos[input1.upper()])
        mao2 = Mao(Gestos[input2.upper()])

        resultado = jogo.play_round(mao1, mao2)
        
        if resultado == "Empate":
            print("Empate!")
        elif resultado == mao1:
            print(f"Mao 1 venceu com {mao1.Gesto.value}!")
        else:
            print(f"Mao 2 venceu com {mao2.Gesto.value}!")

        continuar = input("Deseja continuar? (s/n): ")
        if continuar.lower() != 's':
            break
    except KeyError:
        print("Gesto inválido. Por favor, escolha entre Pedra, Tesoura e Papel.")
        continue
