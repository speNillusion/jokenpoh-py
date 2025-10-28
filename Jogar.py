from Mao import Gestos, Mao

class Jogar:
    def __init__(self):
        pass

    def play_round(self, mao1: Mao, mao2: Mao):
        if mao1.Gesto == mao2.Gesto:
            return "Empate"
        
        winning_conditions = {
            Gestos.PEDRA: Gestos.TESOURA,
            Gestos.TESOURA: Gestos.PAPEL,
            Gestos.PAPEL: Gestos.PEDRA,
        }

        if winning_conditions[mao1.Gesto] == mao2.Gesto:
            return mao1
        else:
            return mao2
