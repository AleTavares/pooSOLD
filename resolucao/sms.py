from notificacao import Notificacao

class SMS(Notificacao):
    def __init__(self):
        super().__init__("SMS")

    def notificar(self, mensagem):
        print(f"[SMS] Enviando para o cliente: '{mensagem}'")