from abc import abstractmethod

class Notificacao:
    def __init__(self, tipo):
        self.tipo = tipo
    
    @abstractmethod
    def notificar(self):
        pass;