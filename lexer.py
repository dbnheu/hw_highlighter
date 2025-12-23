import re
import keyword
from dataclasses import dataclass
from typing import Iterator

@dataclass
class Token:
    type: str
    value: str
    start: int
    end: int

class PythonLexer:
    """ Порядок правил:
    triple-strings → strings → comments → identifiers → operators → other
    """

    def __init__(self):
        self.keywords = set(keyword.kwlist)
        self.builtins = {
            'print', 'len', 'range', 'str', 'int', 'float', 'dict', 'list', 'set',
            'open', 'enumerate', 'map', 'filter', 'zip', 'isinstance', 'super'
        }

        triple_q = r"(?P<TS>'''(?:.|\n)*?'''|\"\"\"(?:.|\n)*?\"\"\")"
        string = r"(?P<S>(?:r|u|f|fr|rf|b)?'(?:\\.|[^'\\])*'|(?:r|u|f|fr|rf|b)?\"(?:\\.|[^\"\\])*\")"
        comment = r"(?P<C>#.*)"
        ident = r"(?P<ID>\b[A-Za-z_][A-Za-z0-9_]*\b)"
        op = r"(?P<OP>[\+\-\*/%=&|\^~<>!:,\.\(\)\[\]\{\};])"
        other = r"(?P<OT>.)"

        pattern = "|".join([
            triple_q,
            string,
            comment,
            ident,
            op,
            other
        ])

        self.regex = re.compile(pattern, re.MULTILINE)

    def tokenize(self, code: str) -> Iterator[Token]:
        for m in self.regex.finditer(code):
            kind = m.lastgroup
            val = m.group(0)
            start = m.start()
            end = m.end()

            if kind == 'ID':
                if val in self.keywords:
                    kind = 'KW'
                elif val in self.builtins:
                    kind = 'BL'
                else:
                    kind = 'NAME'

            yield Token(type=kind, value=val, start=start, end=end)
