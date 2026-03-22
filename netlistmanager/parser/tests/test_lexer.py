import unittest
from netlistmanager.parser.lexer import Lexer

VOLTAGE_DIVIDER_NET = """
* Simple Voltage Divider
V0 gnd n1 10
R1 n1 n2 1000
R2 n2 gnd 2000
"""


class TestLexer(unittest.TestCase):
    def setUp(self):
        self.lexer = Lexer()

    def test_create_lexer(self):
        lexer = Lexer()
        self.assertTrue(lexer is not None)

    def test_scan_simple(self):
        pass
