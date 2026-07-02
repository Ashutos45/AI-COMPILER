import ast
from typing import Any, List, Dict
from ai_compiler.parser.interface import ParserInterface

class PythonASTEngine(ParserInterface):
    def __init__(self):
        self.cache: Dict[str, ast.Module] = {}

    def parse_file(self, file_path: str) -> ast.Module:
        if file_path in self.cache:
            return self.cache[file_path]
            
        with open(file_path, 'r', encoding='utf-8') as f:
            source = f.read()
            
        tree = ast.parse(source, filename=file_path)
        self.cache[file_path] = tree
        return tree

    def extract_functions(self, tree: ast.Module) -> List[ast.FunctionDef]:
        return [node for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)]
        
    def extract_async_functions(self, tree: ast.Module) -> List[ast.AsyncFunctionDef]:
        return [node for node in ast.walk(tree) if isinstance(node, ast.AsyncFunctionDef)]

    def extract_classes(self, tree: ast.Module) -> List[ast.ClassDef]:
        return [node for node in ast.walk(tree) if isinstance(node, ast.ClassDef)]

    def extract_imports(self, tree: ast.Module) -> List[ast.stmt]:
        return [node for node in ast.walk(tree) if isinstance(node, (ast.Import, ast.ImportFrom))]

    def extract_decorators(self, tree: ast.Module) -> List[ast.expr]:
        decorators = []
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                decorators.extend(node.decorator_list)
        return decorators

    def extract_context_managers(self, tree: ast.Module) -> List[ast.stmt]:
        return [node for node in ast.walk(tree) if isinstance(node, (ast.With, ast.AsyncWith))]

    def extract_globals(self, tree: ast.Module) -> List[ast.Global]:
        return [node for node in ast.walk(tree) if isinstance(node, ast.Global)]

    def extract_lambdas(self, tree: ast.Module) -> List[ast.Lambda]:
        return [node for node in ast.walk(tree) if isinstance(node, ast.Lambda)]

    def extract_try_excepts(self, tree: ast.Module) -> List[ast.ExceptHandler]:
        return [node for node in ast.walk(tree) if isinstance(node, ast.ExceptHandler)]
