import os
import sys
import tempfile
import unittest
from pathlib import Path

os.environ["DATABASE_URL"] = f"sqlite:///{Path(tempfile.mkdtemp()) / 'teste.db'}"
sys.path.insert(0, str(Path(__file__).parents[1] / "src" / "backend"))

from fastapi.testclient import TestClient

from main import app

PRODUTO = {
    "name": "Teclado",
    "description": "Teclado mecânico",
    "price": 250.0,
    "category": "Eletrônico",
    "email_supplier": "fornecedor@example.com",
}


class TestProdutos(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def criar(self):
        resposta = self.client.post("/products", json=PRODUTO)
        self.assertEqual(resposta.status_code, 200)
        return resposta.json()["id"]

    def test_cria_e_busca(self):
        produto_id = self.criar()
        resposta = self.client.get(f"/products/{produto_id}")
        self.assertEqual(resposta.json()["name"], "Teclado")

    def test_atualiza_so_o_campo_enviado(self):
        produto_id = self.criar()
        resposta = self.client.put(f"/products/{produto_id}", json={"price": 199.9})
        self.assertEqual(resposta.json()["price"], 199.9)
        self.assertEqual(resposta.json()["name"], "Teclado")

    def test_remove(self):
        produto_id = self.criar()
        self.assertEqual(self.client.delete(f"/products/{produto_id}").status_code, 200)
        self.assertEqual(self.client.get(f"/products/{produto_id}").status_code, 404)

    def test_produto_inexistente_retorna_404(self):
        self.assertEqual(self.client.get("/products/999999").status_code, 404)
        self.assertEqual(self.client.put("/products/999999", json={"price": 1}).status_code, 404)
        self.assertEqual(self.client.delete("/products/999999").status_code, 404)

    def test_rejeita_preco_e_email_invalidos(self):
        self.assertEqual(self.client.post("/products", json=PRODUTO | {"price": -1}).status_code, 422)
        self.assertEqual(self.client.post("/products", json=PRODUTO | {"email_supplier": "x"}).status_code, 422)


if __name__ == "__main__":
    unittest.main()
