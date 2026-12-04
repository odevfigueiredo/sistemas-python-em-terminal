import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class TerminalTests(unittest.TestCase):
    def executar(self, arquivo, entradas):
        resultado = subprocess.run(
            [sys.executable, str(ROOT / arquivo)],
            input="\n".join(entradas) + "\n",
            text=True,
            capture_output=True,
            timeout=5,
            check=True,
        )
        return resultado.stdout

    def test_mudanca_de_faixa_etaria(self):
        for idade, valor in [("18", "100.0"), ("19", "150.0")]:
            with self.subTest(idade=idade):
                saida = self.executar("questao1_plano_saude.py", ["100", idade])
                self.assertIn("R$ " + valor, saida)

    def test_pizzaria_soma_dois_pedidos(self):
        saida = self.executar("questao2_pizzaria.py", ["PS", "P", "S", "PD", "G", "N"])
        self.assertIn("O valor total a ser pago: R$ 96", saida)

    def test_madeira_com_frete(self):
        saida = self.executar("questao3_madeireira.py", ["PIN", "10", "1"])
        self.assertIn("Total: R$ 2504.0", saida)

    def test_ciclo_de_um_contato(self):
        entradas = ["1", "Ana", "Teste", "0000", "2", "2", "1", "4", "3", "1", "4"]
        saida = self.executar("questao4_contatos.py", entradas)
        self.assertIn("Nome: Ana", saida)
        self.assertIn("id 1 removido com sucesso!", saida)
