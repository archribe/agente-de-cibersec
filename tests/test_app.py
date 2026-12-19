import os
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
import app


class SenhasSegurasTest(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.original_dir = os.getcwd()
        os.chdir(self.temp_dir.name)
        with sqlite3.connect("banco_de_dados.db") as conexao:
            conexao.execute(
                "CREATE TABLE usuarios (username TEXT UNIQUE, password_hash TEXT NOT NULL)"
            )

    def tearDown(self):
        os.chdir(self.original_dir)
        self.temp_dir.cleanup()

    def test_hash_usa_salt_e_verifica_senha_sem_guardar_texto_puro(self):
        senha = "uma-senha-de-teste"
        primeiro_hash = app.hash_senha(senha)
        segundo_hash = app.hash_senha(senha)

        self.assertNotEqual(primeiro_hash, segundo_hash)
        self.assertNotIn(senha, primeiro_hash)
        self.assertTrue(app.verificar_senha(senha, primeiro_hash))
        self.assertFalse(app.verificar_senha("senha-incorreta", primeiro_hash))

    def test_criacao_e_login_guardam_e_validam_apenas_hash(self):
        app.criar_usuario("aluna", "senha-segura")

        with sqlite3.connect("banco_de_dados.db") as conexao:
            valor_armazenado = conexao.execute(
                "SELECT password_hash FROM usuarios WHERE username = ?", ("aluna",)
            ).fetchone()[0]

        self.assertNotEqual(valor_armazenado, "senha-segura")
        self.assertEqual(app.fazer_login("aluna", "senha-segura"), "Acesso Permitido!")
        self.assertEqual(app.fazer_login("aluna", "incorreta"), "Acesso Negado.")
        self.assertEqual(app.fazer_login("' OR 1=1 --", "qualquer"), "Acesso Negado.")


if __name__ == "__main__":
    unittest.main()
