from enum import Enum

class Gestos(Enum):
    PEDRA = "Pedra"
    PAPEL = "Papel"
    TESOURA = "Tesoura"

class Mao:
    _gesto: Gestos = None
    def __init__(self, Gesto: Gestos):
        if not isinstance(Gesto, Gestos):
            raise ValueError("Gesto inválido. Use Gestos.PEDRA, Gestos.PAPEL ou Gestos.TESOURA.")
        self._gesto = Gesto
    
    #Getter
    @property
    def Gesto(self) -> Gestos:
        return self._gesto

     #Setter
    @Gesto.setter
    def Gesto(self, Gesto: Gestos):
        if not isinstance(Gesto, Gestos): raise ValueError("Gesto inválido. Use Gestos.PEDRA, Gestos.PAPEL ou Gestos.TESOURA.")
        self._gesto = Gesto

