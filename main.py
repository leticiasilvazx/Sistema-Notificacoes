from abc import ABC, abstractmethod

class Notificador(ABC):
    @abstractmethod
    def enviar(self, destinatario, mensagem):
        pass

class EmailNotificador(Notificador):

    def enviar(self, destinatario, mensagem):
        print("\n--- NOTIFICAÇÃO POR EMAIL ---")
        print("Destinatário:", destinatario)
        print("Mensagem:", mensagem)
        print("Email enviado com sucesso!")

class SMSNotificador(Notificador):

    def enviar(self, destinatario, mensagem):
        print("\n--- NOTIFICAÇÃO POR SMS ---")
        print("Destinatário:", destinatario)
        print("Mensagem:", mensagem)
        print("SMS enviado com sucesso!")

class PushNotificador(Notificador):

    def enviar(self, destinatario, mensagem):
        print("\n--- NOTIFICAÇÃO PUSH ---")
        print("Destinatário:", destinatario)
        print("Mensagem:", mensagem)
        print("Notificação Push enviada com sucesso!")

class CriadorNotificacao(ABC):
    @abstractmethod
    def factory_method(self):
        pass

    def enviar_notificacao(self, destinatario, mensagem):
        notificador = self.factory_method()
        notificador.enviar(destinatario, mensagem)

class CriadorEmail(CriadorNotificacao):

    def factory_method(self):
        return EmailNotificador()

class CriadorSMS(CriadorNotificacao):

    def factory_method(self):
        return SMSNotificador()

class CriadorPush(CriadorNotificacao):

    def factory_method(self):
        return PushNotificador()

def main():

    print("==================")
    print("       SISTEMA DE NOTIFICAÇÕES")
    print("==================")

    print("\nEscolha o tipo de notificação:")
    print("1 - Email")
    print("2 - SMS")
    print("3 - Push")

    opcao = input("\nDigite sua opção: ")

    destinatario = input("Digite o destinatário: ")
    mensagem = input("Digite a mensagem: ")

    if opcao == "1":
        criador = CriadorEmail()

    elif opcao == "2":
        criador = CriadorSMS()

    elif opcao == "3":
        criador = CriadorPush()

    else:
        print("\nOpção inválida!")
        return

    criador.enviar_notificacao(destinatario, mensagem)

if __name__ == "__main__":
    main()