import ast
from pathlib import Path

for file in Path("notes").rglob("*.py"):
    tree = ast.parse(file.read_text())
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom):
            print(file, node.module)
        elif isinstance(node, ast.Import):
            for alias in node.names:
                print(file, alias.name)
