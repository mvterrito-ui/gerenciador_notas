"""
Testes do sistema de notas.
"""

import unittest
from gerenciador_notas import calcular_media, verificar_aprovacao


class TestSistemaNotas(unittest.TestCase):

    def test_aprovacao(self):
        media = calcular_media([8, 7, 9])
        self.assertEqual(verificar_aprovacao(media), "Aprovado")

        media = calcular_media([5, 5, 6])
        self.assertEqual(verificar_aprovacao(media), "Reprovado")

    def test_media_minima_zero(self):
        media = calcular_media([1, 2, 3])
        self.assertEqual(verificar_aprovacao(media, 0), "Aprovado")

    def test_lista_vazia(self):
        with self.assertRaises(ZeroDivisionError):
            calcular_media([])