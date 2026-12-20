
from cryptography.fernet import Fernet
from pathlib import Path

# Caminhos dos arquivos do laboratório
PASTA_TESTE = Path("test_files")
ARQUIVO_ORIGINAL = PASTA_TESTE / "exemplo.txt"
ARQUIVO_CRIPTOGRAFADO = PASTA_TESTE / "exemplo.txt.fernet"
CHAVE_ARQUIVO = Path("chave.key")


def gerar_chave():
    """Gera uma chave somente se ela ainda não existir."""
    if CHAVE_ARQUIVO.exists():
        print("Chave já existente. Mantendo a chave atual.")
        return

    chave = Fernet.generate_key()
    CHAVE_ARQUIVO.write_bytes(chave)

    print("Chave gerada com sucesso!")


def carregar_chave():
    """Carrega a chave do laboratório."""
    if not CHAVE_ARQUIVO.exists():
        raise FileNotFoundError("Chave não encontrada.")

    return CHAVE_ARQUIVO.read_bytes()


def criptografar_arquivo():
    """Criptografa uma cópia do arquivo de teste."""
    if not ARQUIVO_ORIGINAL.exists():
        raise FileNotFoundError(
            f"Arquivo não encontrado: {ARQUIVO_ORIGINAL}"
        )

    if ARQUIVO_CRIPTOGRAFADO.exists():
        raise FileExistsError(
            "O arquivo criptografado já existe. "
            "Não será sobrescrito."
        )

    chave = carregar_chave()
    fernet = Fernet(chave)

    dados = ARQUIVO_ORIGINAL.read_bytes()
    dados_criptografados = fernet.encrypt(dados)

    ARQUIVO_CRIPTOGRAFADO.write_bytes(dados_criptografados)

    print("Cópia criptografada com sucesso!")
    print(f"Arquivo original preservado: {ARQUIVO_ORIGINAL}")
    print(f"Resultado: {ARQUIVO_CRIPTOGRAFADO}")


def main():
    try:
        PASTA_TESTE.mkdir(exist_ok=True)

        gerar_chave()
        criptografar_arquivo()

    except Exception as erro:
        print(f"Erro: {erro}")


if __name__ == "__main__":
    main()
