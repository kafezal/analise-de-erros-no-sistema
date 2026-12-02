import unittest
from loja import calcular_total


class TestCalcularTotal(unittest.TestCase):

    def test_premium_com_desconto(self):
        self.assertAlmostEqual(calcular_total(250, "premium"), 225.00)

    def test_comum_com_desconto(self):
        self.assertAlmostEqual(calcular_total(300, "comum"), 285.00)

    # # Compra premium exatamente em R$ 200,00
    def test_premium_no_limite_desconto(self):
        self.assertAlmostEqual(calcular_total(400, "premium"), 360.00)

    # # Compra premium abaixo do limite
    def test_premium_abaixo_do_limite(self):
        self.assertAlmostEqual(calcular_total(100, "premium"), 100.00)

    # # Compra comum abaixo do limite
    def test_comum_abaixo_do_limite(self):
        self.assertAlmostEqual(calcular_total(299.99, "comum"), 299.99)

    # # Valor zero ou negativo
    def test_valor_zero(self):
        with self.assertRaises(ValueError):
            calcular_total(0, "comum")

    # def test_valor_negativo(self):
        with self.assertRaises(ValueError):
            calcular_total(-50, "premium")

    # # Tipo de cliente inválido
    def test_tipo_cliente_invalido(self):
        with self.assertRaises(ValueError):
            calcular_total(100, "vip")


if __name__ == "__main__":
    unittest.main()
