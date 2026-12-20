
# Simulador educacional de Keylogger
# Registra somente texto fornecido voluntariamente no terminal.

def registrar_teclas():
    print("=== Simulador de Keylogger ===")
    print("Digite um texto fictício para simular as teclas.")
    print("Digite SAIR para finalizar.\n")

    with open("log.txt", "a", encoding="utf-8") as arquivo:
        while True:
            texto = input("Digite o texto: ")

            if texto.upper() == "SAIR":
                print("Simulação encerrada.")
                break

            arquivo.write(texto + "\n")
            print("Registro de teste armazenado.\n")


if __name__ == "__main__":
    registrar_teclas()
