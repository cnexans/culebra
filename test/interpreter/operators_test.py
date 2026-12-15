from unittest import TestCase

from culebra.interpreter.interpreter import Interpreter
from culebra.lexer import Lexer
from culebra.parser import Parser


class TestExpressions(TestCase):
    def evaluate(self, source):
        parser = Parser(Lexer().tokenize(source))
        program = parser.parse()
        interpreter = Interpreter()
        interpreter.evaluate(program)
        return interpreter.root_environment.get("result")

    def test_parameter_shadows_global(self):
        self.assertEqual(self.evaluate("""
x = 10
def increment(x):
    x = x + 1
    return x
value = increment(2)
result = [x, value]
"""), [10, 3])

    def test_prefix_precedence(self):
        self.assertEqual(self.evaluate("result = [-12 - 1, -(12 - 1), --3 + 4]"), [-13, -11, 7])

    def test_division_and_remainder(self):
        self.assertEqual(self.evaluate("result = [7 / 2, -7 // 2, -7 % 2, 5 + 11 % 4 * 2]"),
                         [3.5, -4, 1, 11])

    def test_large_integer_division(self):
        self.assertEqual(self.evaluate("result = 9007199254740993 // 1"), 9007199254740993)

    def test_zero_divisor(self):
        for operator in ("%", "//"):
            with self.subTest(operator=operator), self.assertRaises(ZeroDivisionError):
                self.evaluate(f"result = 5 {operator} 0")
