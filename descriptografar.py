
from cryptography.fernet import Fernet, InvalidToken
from pathlib import Path

# Caminhos dos arquivos do laboratório
ARQUIVO_CRIPTOGRAFADO = Path("test_files/exemplo.txt.fernet")
ARQUIVO_RESTAURADO = Path("test_files/exemplo_restaurado.txt")
CHAVE_ARQUIVO = Path("chave.key")


def carregar_chave():
    """Carrega a chave utilizada na criptografia."""
    if not CHAVE_ARQUIVO.exists():
        raise FileNotFoundError("Chave não encontrada.")

    return CHAVE_ARQUIVO.read_bytes()


def descriptografar_arquivo():
    """Descriptografa o arquivo para uma nova cópia."""
    if not ARQUIVO_CRIPTOGRAFADO.exists():
        raise FileNotFoundError("Arquivo criptografado não encontrado.")

    if ARQUIVO_RESTAURADO.exists():
        raise FileExistsError(
            "O arquivo restaurado já existe. "
            "Não será sobrescrito."
        )

    chave = carregar_chave()
    fernet = Fernet(chave)

    dados = ARQUIVO_CRIPTOGRAFADO.read_bytes()
    dados_restaurados = fernet.decrypt(dados)

    ARQUIVO_RESTAURADO.write_bytes(dados_restaurados)

    print("Arquivo descriptografado com sucesso!")
    print(f"Arquivo restaurado: {ARQUIVO_RESTAURADO}")


def main():
    try:
        descriptografar_arquivo()

    except InvalidToken:
        print("Erro: chave incorreta ou arquivo inválido.")

    except Exception as erro:
        print(f"Erro: {erro}")


if __name__ == "__main__":
    main()
