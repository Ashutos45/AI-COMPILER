import os
import ast
import time
import logging
from typing import List, Dict, Tuple
from datetime import datetime
from ai_compiler.git_integration.scanner import GitScanner
from ai_compiler.ast_engine.python_engine import PythonASTEngine
from ai_compiler.knowledge_base.models import KnowledgeBaseData, LegacyPattern, LegacyExample, KBMetaData

logger = logging.getLogger(__name__)

class LegacyScanner:
    def __init__(self, repo_path: str, ast_engine: PythonASTEngine):
        self.repo_path = repo_path
        self.ast_engine = ast_engine
        self.git_scanner = GitScanner(repo_path)

    def scan(self, guideline_version: str) -> KnowledgeBaseData:
        start_time = time.time()
        
        # Get all tracked python files to build legacy knowledge base
        try:
            # We want all files in repo, not just modified.
            # Using git ls-files equivalent or just walk and ignore .git
            python_files = []
            for root, dirs, files in os.walk(self.repo_path):
                if '.git' in dirs:
                    dirs.remove('.git')
                if '.venv' in dirs:
                    dirs.remove('.venv')
                if '.ai_compiler' in dirs:
                    dirs.remove('.ai_compiler')
                for f in files:
                    if f.endswith('.py'):
                        python_files.append(os.path.join(root, f))
        except Exception as e:
            logger.error(f"Failed to discover files for legacy scan: {e}")
            python_files = []

        logger.info(f"Scanning {len(python_files)} legacy files to learn patterns...")

        logging_stats = {"logger": 0, "print": 0}
        logging_examples = {"logger": [], "print": []}
        
        naming_stats = {"snake_case": 0, "camelCase": 0}
        naming_examples = {"snake_case": [], "camelCase": []}
        
        total_functions = 0
        
        for file_path in python_files:
            try:
                tree = self.ast_engine.parse_file(file_path)
                
                # Check Logging (Calls to print vs logger.xxx)
                for node in ast.walk(tree):
                    if isinstance(node, ast.Call):
                        if isinstance(node.func, ast.Name) and node.func.id == "print":
                            logging_stats["print"] += 1
                            if len(logging_examples["print"]) < 3:
                                logging_examples["print"].append(LegacyExample(file_path=file_path, snippet="print(...)"))
                        elif isinstance(node.func, ast.Attribute):
                            if isinstance(node.func.value, ast.Name) and node.func.value.id in ["logger", "logging"]:
                                logging_stats["logger"] += 1
                                if len(logging_examples["logger"]) < 3:
                                    logging_examples["logger"].append(LegacyExample(file_path=file_path, snippet=f"logger.{node.func.attr}(...)"))

                # Check Naming Conventions
                functions = self.ast_engine.extract_functions(tree)
                total_functions += len(functions)
                for func in functions:
                    # Ignore dunder methods
                    if func.name.startswith("__") and func.name.endswith("__"):
                        continue
                    if "_" in func.name and func.name.islower():
                        naming_stats["snake_case"] += 1
                        if len(naming_examples["snake_case"]) < 3:
                            naming_examples["snake_case"].append(LegacyExample(file_path=file_path, snippet=f"def {func.name}(...):", function_name=func.name))
                    elif any(c.isupper() for c in func.name) and not func.name.isupper():
                        naming_stats["camelCase"] += 1
                        if len(naming_examples["camelCase"]) < 3:
                            naming_examples["camelCase"].append(LegacyExample(file_path=file_path, snippet=f"def {func.name}(...):", function_name=func.name))
            
            except Exception as e:
                logger.debug(f"Legacy scanner failed to parse {file_path}: {e}")

        # Compute Patterns
        patterns = {}
        
        # Logging Pattern
        total_logs = sum(logging_stats.values())
        if total_logs > 0:
            dominant_log = max(logging_stats, key=logging_stats.get)
            cov = logging_stats[dominant_log] / total_logs
            conf = "Very High" if cov > 0.9 else ("High" if cov > 0.75 else "Medium")
            patterns["logging_style"] = LegacyPattern(
                pattern_type="Structured Logging",
                value=dominant_log,
                frequency=logging_stats[dominant_log],
                coverage_percentage=round(cov, 2),
                confidence=conf,
                representative_examples=logging_examples[dominant_log]
            )
            
        # Naming Pattern
        total_naming = sum(naming_stats.values())
        if total_naming > 0:
            dominant_name = max(naming_stats, key=naming_stats.get)
            cov = naming_stats[dominant_name] / total_naming
            conf = "Very High" if cov > 0.9 else ("High" if cov > 0.75 else "Medium")
            patterns["naming_convention"] = LegacyPattern(
                pattern_type="Naming Convention",
                value=dominant_name,
                frequency=naming_stats[dominant_name],
                coverage_percentage=round(cov, 2),
                confidence=conf,
                representative_examples=naming_examples[dominant_name]
            )

        metadata = KBMetaData(
            repository_name=os.path.basename(os.path.abspath(self.repo_path)),
            commit_sha=self.git_scanner.repo.head.commit.hexsha if self.git_scanner.is_valid else "unknown",
            last_scan_time=datetime.now().isoformat(),
            total_files=len(python_files),
            total_functions=total_functions,
            guideline_version=guideline_version
        )
        
        logger.info(f"Legacy scan complete in {round(time.time() - start_time, 2)}s.")
        return KnowledgeBaseData(metadata=metadata, patterns=patterns)
