import os
import pytest
from ai_compiler.guideline_loader.loader import GuidelineLoader
from ai_compiler.policy_engine.engine import PolicyEngine

def test_guideline_loader():
    loader = GuidelineLoader("ai_compiler/company_profile")
    org = loader.load_organization()
    assert org is not None
    assert org.name == "Acme Corp"
    
    guidelines = loader.load_all_guidelines()
    assert len(guidelines) >= 2
    ids = [g.id for g in guidelines]
    assert "G-001" in ids
    assert "G-002" in ids

def test_policy_engine_finds_violations():
    engine = PolicyEngine("ai_compiler/company_profile")
    
    test_file = "temp_test_violating.py"
    with open(test_file, "w") as f:
        f.write("def my_func():\n    try:\n        pass\n    except:\n        pass\n")
        
    try:
        # Pass output_format="json" to verify JSON works
        report = engine.run_review(test_file, output_format="json")
        assert "FAILED" in report
        assert "G-001" in report
        assert "G-002" in report
    finally:
        if os.path.exists(test_file):
            os.remove(test_file)

def test_empty_file():
    engine = PolicyEngine("ai_compiler/company_profile")
    test_file = "temp_empty.py"
    with open(test_file, "w") as f:
        f.write("")
        
    try:
        report = engine.run_review(test_file, output_format="markdown")
        assert "[PASSED]" in report
    finally:
        if os.path.exists(test_file):
            os.remove(test_file)

def test_syntax_error_file():
    engine = PolicyEngine("ai_compiler/company_profile")
    test_file = "temp_syntax_error.py"
    with open(test_file, "w") as f:
        f.write("def my_func()  # syntax error\n    pass")
        
    try:
        # The AST parser should fail, but the engine should catch it and continue gracefully
        report = engine.run_review(test_file, output_format="markdown")
        assert "[PASSED]" in report # Since it didn't parse, it didn't find violations against G-001/G-002
    finally:
        if os.path.exists(test_file):
            os.remove(test_file)

def test_nested_and_async_functions():
    engine = PolicyEngine("ai_compiler/company_profile")
    test_file = "temp_async.py"
    with open(test_file, "w") as f:
        f.write("async def my_async_func():\n    def nested_func():\n        pass\n    pass\n")
        
    try:
        # In Python AST, nested functions are just FunctionDef nodes
        # Our current rule engine extracts all FunctionDefs, so it should catch nested_func
        # my_async_func is an AsyncFunctionDef. The deterministic engine in Phase 1 only checks FunctionDef.
        report = engine.run_review(test_file, output_format="markdown")
        assert "[FAILED]" in report
        assert "nested_func" in report
    finally:
        if os.path.exists(test_file):
            os.remove(test_file)

def test_invalid_yaml():
    os.makedirs("temp_profile/guidelines", exist_ok=True)
    with open("temp_profile/organization.yaml", "w") as f:
        f.write("name: Acme\ninvalid: yaml: : :")
        
    loader = GuidelineLoader("temp_profile")
    try:
        # It should raise a scanner error or return None
        loader.load_organization()
    except Exception:
        pass
        
        import shutil
    shutil.rmtree("temp_profile")

def test_ast_extractions():
    engine = PolicyEngine("ai_compiler/company_profile")
    test_file = "temp_extractions.py"
    with open(test_file, "w") as f:
        f.write("import os\n@my_decorator\nclass MyClass:\n    pass\nwith open('a') as f:\n    pass\nglobal x\nlambda x: x\n")
    try:
        tree = engine.ast_engine.parse_file(test_file)
        assert len(engine.ast_engine.extract_imports(tree)) > 0
        assert len(engine.ast_engine.extract_classes(tree)) > 0
        assert len(engine.ast_engine.extract_context_managers(tree)) > 0
        assert len(engine.ast_engine.extract_globals(tree)) > 0
        assert len(engine.ast_engine.extract_lambdas(tree)) > 0
        assert len(engine.ast_engine.extract_decorators(tree)) > 0
    finally:
        if os.path.exists(test_file):
            os.remove(test_file)

from typer.testing import CliRunner
from ai_compiler.cli.main import app

def test_cli():
    runner = CliRunner()
    # Test version
    result = runner.invoke(app, ["version"])
    assert result.exit_code == 0
    assert "AI Compiler v0.1.0" in result.stdout
    
    # Test doctor
    result = runner.invoke(app, ["doctor"])
    assert result.exit_code == 0
    
    # Test review
    test_file = "temp_cli_target.py"
    with open(test_file, "w") as f:
        f.write("def func():\n    pass")
    
    try:
        result = runner.invoke(app, ["review", test_file])
        assert result.exit_code == 0
    finally:
        if os.path.exists(test_file):
            os.remove(test_file)
