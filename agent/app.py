import hashlib
import hmac
import sqlite3
from contextlib import closing
from secrets import token_bytes


_DB_PATH = "banco_de_dados.db"
_HASH_ALGORITHM = "pbkdf2_sha256"
_HASH_ITERATIONS = 600_000
_SALT_BYTES = 16
_HASH_BYTES = 32
_DUMMY_HASH = (
    f"{_HASH_ALGORITHM}${_HASH_ITERATIONS}$"
    f"{'00' * _SALT_BYTES}${'00' * _HASH_BYTES}"
)


def hash_senha(senha):
    if not isinstance(senha, str) or not senha:
        raise ValueError("A senha deve ser uma string não vazia.")

    sal = token_bytes(_SALT_BYTES)
    derivado = hashlib.pbkdf2_hmac(
        "sha256",
        senha.encode("utf-8"),
        sal,
        _HASH_ITERATIONS,
        dklen=_HASH_BYTES,
    )
    return f"{_HASH_ALGORITHM}${_HASH_ITERATIONS}${sal.hex()}${derivado.hex()}"


def verificar_senha(senha, senha_hash):
    if not isinstance(senha, str) or not senha or not isinstance(senha_hash, str):
        return False

    try:
        algoritmo, iteracoes, sal_hex, hash_hex = senha_hash.split("$")
        if (
            algoritmo != _HASH_ALGORITHM
            or int(iteracoes) != _HASH_ITERATIONS
            or len(sal_hex) != _SALT_BYTES * 2
            or len(hash_hex) != _HASH_BYTES * 2
        ):
            return False
        sal = bytes.fromhex(sal_hex)
        hash_esperado = bytes.fromhex(hash_hex)
    except (ValueError, TypeError):
        return False

    hash_calculado = hashlib.pbkdf2_hmac(
        "sha256",
        senha.encode("utf-8"),
        sal,
        _HASH_ITERATIONS,
        dklen=_HASH_BYTES,
    )
    return hmac.compare_digest(hash_calculado, hash_esperado)


def criar_usuario(usuario, senha):
    if not isinstance(usuario, str) or not usuario:
        raise ValueError("O usuário deve ser uma string não vazia.")

    senha_hash = hash_senha(senha)
    with closing(sqlite3.connect(_DB_PATH)) as conexao:
        with conexao:
            conexao.execute(
                "INSERT INTO usuarios (username, password_hash) VALUES (?, ?)",
                (usuario, senha_hash),
            )


def fazer_login(usuario, senha):
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Negado."

    with closing(sqlite3.connect(_DB_PATH)) as conexao:
        registro = conexao.execute(
            "SELECT password_hash FROM usuarios WHERE username = ?",
            (usuario,),
        ).fetchone()

    hash_armazenado = registro[0] if registro else _DUMMY_HASH
    senha_valida = verificar_senha(senha, hash_armazenado)
    if registro and senha_valida:
        return "Acesso Permitido!"
    return "Acesso Negado."

