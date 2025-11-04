import unittest
import sqlite3
import sys
import os

# Adiciona o diretório raiz do projeto ao sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '.')))

import database

class TestDatabase(unittest.TestCase):

    def setUp(self):
        # Usar um banco de dados em memória para os testes
        self.conn = sqlite3.connect(':memory:')
        # Redireciona a função get_db_connection para usar a conexão em memória
        database.get_db_connection = lambda: self.conn
        database.create_table()

    def tearDown(self):
        self.conn.close()

    def test_add_and_get_tracking_code(self):
        # Testa se um código adicionado pode ser recuperado com o status correto
        print("Executando test_add_and_get_tracking_code...")
        code = "TESTE123"
        status = "Em Trânsito"
        database.add_tracking_code(code, status)

        retrieved_tracking = database.get_tracking_status(code)
        self.assertIsNotNone(retrieved_tracking)
        self.assertEqual(retrieved_tracking['code'], code)
        self.assertEqual(retrieved_tracking['status'], status)
        print("Teste concluído com sucesso.")

    def test_get_nonexistent_tracking_code(self):
        # Testa se a busca por um código inexistente retorna None
        print("Executando test_get_nonexistent_tracking_code...")
        retrieved_tracking = database.get_tracking_status("NAOEXISTE")
        self.assertIsNone(retrieved_tracking)
        print("Teste concluído com sucesso.")

if __name__ == '__main__':
    unittest.main()