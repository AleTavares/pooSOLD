from notificacao import Notificacao

class Email(Notificacao):
    def __init__(self):
        super().__init__("E-mail")

    def notificar(self, mensagem):
        print(mensagem)