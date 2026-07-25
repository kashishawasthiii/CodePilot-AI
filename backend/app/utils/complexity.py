import ast

def calculate_complexity(code: str):

    tree = ast.parse(code)

    functions = 0
    classes = 0
    loops = 0
    ifs = 0

    for node in ast.walk(tree):

        if isinstance(node, ast.FunctionDef):
            functions += 1

        elif isinstance(node, ast.ClassDef):
            classes += 1

        elif isinstance(node, (ast.For, ast.While)):
            loops += 1

        elif isinstance(node, ast.If):
            ifs += 1

    return {
        "lines": len(code.splitlines()),
        "functions": functions,
        "classes": classes,
        "loops": loops,
        "if_statements": ifs,
        "complexity_score": functions + classes + loops + ifs
    }