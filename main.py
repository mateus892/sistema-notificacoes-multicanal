
from abc import ABC, abstractmethod


# =====================================
# PADRAO STRATEGY
# =====================================

class EstrategiaEnvio(ABC):

    @abstractmethod
    def executar(self, mensagem, destinatario):
        pass


class EnvioEmail(EstrategiaEnvio):

    def executar(self, mensagem, destinatario):
        print("\n[EMAIL]")
        print("Destinatario:", destinatario)
        print("Mensagem:", mensagem)
        print("E-mail enviado com sucesso!")


class EnvioSMS(EstrategiaEnvio):

    def executar(self, mensagem, destinatario):
        print("\n[SMS]")
        print("Destinatario:", destinatario)
        print("Mensagem:", mensagem)
        print("SMS enviado com sucesso!")


class EnvioPush(EstrategiaEnvio):

    def executar(self, mensagem, destinatario):
        print("\n[PUSH]")
        print("Destinatario:", destinatario)
        print("Mensagem:", mensagem)
        print("Notificacao Push enviada com sucesso!")


# =====================================
# CLASSE NOTIFICADOR
# =====================================

class Notificador:

    def __init__(self, estrategia):
        self.estrategia = estrategia

    def enviar(self, mensagem, destinatario):
        self.estrategia.executar(mensagem, destinatario)


class NotificadorEmail(Notificador):

    def __init__(self):
        super().__init__(EnvioEmail())


class NotificadorSMS(Notificador):

    def __init__(self):
        super().__init__(EnvioSMS())


class NotificadorPush(Notificador):

    def __init__(self):
        super().__init__(EnvioPush())


# =====================================
# PADRAO FACTORY METHOD
# =====================================

class CriadorNotificador(ABC):

    @abstractmethod
    def criar_notificador(self):
        pass


class CriadorEmail(CriadorNotificador):

    def criar_notificador(self):
        return NotificadorEmail()


class CriadorSMS(CriadorNotificador):

    def criar_notificador(self):
        return NotificadorSMS()


class CriadorPush(CriadorNotificador):

    def criar_notificador(self):
        return NotificadorPush()


# =====================================
# PROGRAMA PRINCIPAL
# =====================================

def main():

    criadores = {
        "1": CriadorEmail(),
        "2": CriadorSMS(),
        "3": CriadorPush()
    }

    print("\n==============================")
    print(" SISTEMA DE NOTIFICACOES")
    print("==============================")

    print("1 - E-mail")
    print("2 - SMS")
    print("3 - Push")

    opcao = input("\nEscolha o canal: ")

    if opcao not in criadores:
        print("Opcao invalida!")
        return

    destinatario = input("Informe o destinatario: ")
    mensagem = input("Digite a mensagem: ")

    criador = criadores[opcao]

    notificador = criador.criar_notificador()

    notificador.enviar(mensagem, destinatario)


if __name__ == "__main__":
    main()
