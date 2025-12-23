import unittest
from lexer import PythonLexer

class TestLexer(unittest.TestCase):
    def setUp(self):
        self.lex = PythonLexer()

    def test_basic_tokens(self):
        code = "def foo(x):\n    # comment\n    return x + 1\n"
        toks = list(self.lex.tokenize(code))
        types = [t.type for t in toks]
        self.assertIn('KW', types)
        self.assertIn('C', types)
        self.assertIn('NAME', types)

    def test_strings(self):
        code = "s = '''multi\nline'''"
        toks = list(self.lex.tokenize(code))
        self.assertTrue(any(t.type == 'TS' for t in toks))

if __name__ == "__main__":
    unittest.main()
