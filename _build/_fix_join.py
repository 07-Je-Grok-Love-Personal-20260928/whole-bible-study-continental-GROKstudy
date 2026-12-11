from pathlib import Path
import re, ast
p = Path('_build/p_topics.py')
t = p.read_text()
t2, n = re.subn(r"return\s*'\n'\.join\(c\)", "return chr(10).join(c)", t)
print('replacements', n)
if n == 0:
    t2, n = re.subn(r"return\s*'\\n'\.join\(c\)", "return chr(10).join(c)", t)
    print('alt replacements', n)
p.write_text(t2)
ast.parse(p.read_text())
print('AST OK')
