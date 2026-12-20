
import smtplib
import os
from email.mime.text import MIMEText
from getpass import getpass

def enviar_email_teste():
    print("=== Teste de envio de e-mail ===")

    email_origem = input("E-mail de origem: ")
    email_destino = input("E-mail de destino: ")
    senha_email = getpass("Senha de aplicativo: ")

    # Mensagem fictícia, sem registros de teclado.
    mensagem = "Este é um e-mail de teste do laboratório de Python."

    msg = MIMEText(mensagem, "plain", "utf-8")
    msg["Subject"] = "Teste SMTP - Laboratório Python"
    msg["From"] = email_origem
    msg["To"] = email_destino

    try:
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(email_origem, senha_email)
            server.send_message(msg)

        print("E-mail de teste enviado com sucesso!")

    except Exception as erro:
        print("Erro ao enviar e-mail:", erro)


if __name__ == "__main__":
    enviar_email_teste()
