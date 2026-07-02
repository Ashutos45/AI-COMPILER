import os
import time
import logging
from typing import List
from datetime import datetime
from ai_compiler.guideline_loader.loader import GuidelineLoader
from ai_compiler.ast_engine.python_engine import PythonASTEngine
from ai_compiler.violation_engine.rule_engine import DeterministicRuleEngine
from ai_compiler.violation_engine.models import Violation
from ai_compiler.report_generator.generator import ReportGenerator, ReportMetadata
from ai_compiler.static_analysis.runners import BanditRunner, SemgrepRunner
from ai_compiler.git_integration.scanner import GitScanner
from ai_compiler.knowledge_base.local_store import LocalJsonKnowledgeStore
from ai_compiler.legacy_engine.scanner import LegacyScanner
from ai_compiler.retriever.retriever import KnowledgeRetriever
from ai_compiler.violation_engine.legacy_comparator import LegacyComparator
from ai_compiler.reasoning_engine.engine import LocalReasoningEngine

logger = logging.getLogger(__name__)

class PolicyEngine:
    def __init__(self, profile_path: str):
        self.profile_path = profile_path
        self.loader = GuidelineLoader(profile_path)
        self.organization = self.loader.load_organization()
        self.guidelines = self.loader.load_all_guidelines()
        
        self.ast_engine = PythonASTEngine()
        self.rule_engine = DeterministicRuleEngine(self.guidelines)
        self.report_generator = ReportGenerator()
        
        self.bandit = BanditRunner()
        self.semgrep = SemgrepRunner()

        self.knowledge_store = LocalJsonKnowledgeStore()
        self.legacy_comparator = LegacyComparator()
        
        self.reasoning_engine = LocalReasoningEngine()
        
        logger.info(f"PolicyEngine initialized. Loaded {len(self.guidelines)} guidelines.")

    def run_review(self, target_path: str, diff_only: bool = False, output_format: str = "markdown") -> str:
        start_time = time.time()
        
        repo_base = target_path if os.path.isdir(target_path) else os.path.dirname(target_path) or "."
        
        # Phase 3: Legacy Knowledge Engine
        # Try to load existing knowledge base, if none exists, scan.
        kb_data = self.knowledge_store.load()
        if not kb_data:
            logger.info("No legacy Knowledge Base found. Scanning repository...")
            legacy_scanner = LegacyScanner(repo_base, self.ast_engine)
            kb_data = legacy_scanner.scan(self.organization.version if self.organization else "1.0")
            self.knowledge_store.save(kb_data)
        else:
            logger.info("Using cached legacy Knowledge Base.")

        retriever = KnowledgeRetriever(self.knowledge_store)
        legacy_patterns = retriever.retrieve_patterns()

        violations: List[Violation] = []
        python_files = []
        
        if diff_only:
            git_scanner = GitScanner(target_path if os.path.isdir(target_path) else os.path.dirname(target_path) or ".")
            python_files = git_scanner.get_modified_files()
            logger.info(f"Diff mode enabled. Found {len(python_files)} modified Python files.")
        else:
            if os.path.isfile(target_path):
                if target_path.endswith('.py'):
                    python_files.append(target_path)
            elif os.path.isdir(target_path):
                for root, _, files in os.walk(target_path):
                    for file in files:
                        if file.endswith('.py'):
                            python_files.append(os.path.join(root, file))
            logger.info(f"Found {len(python_files)} files to scan.")

        # 1. AST Analysis & Legacy Comparison
        for file_path in python_files:
            try:
                tree = self.ast_engine.parse_file(file_path)
                
                # Rule Engine
                file_violations = self.rule_engine.analyze_file(file_path, tree, self.ast_engine)
                violations.extend(file_violations)
                
                # Legacy Comparator
                legacy_violations = self.legacy_comparator.compare(file_path, tree, legacy_patterns, self.ast_engine)
                violations.extend(legacy_violations)
                
            except Exception as e:
                logger.error(f"Failed to parse {file_path}: {e}")

        # 2. Static Analysis (if target is a file or directory that exists)
        # Note: In diff mode, we might want to run Bandit/Semgrep only on the modified files.
        # For simplicity, we can pass individual files if we are in diff mode, or the whole dir.
        if diff_only:
            for file_path in python_files:
                violations.extend(self.bandit.run(file_path))
                violations.extend(self.semgrep.run(file_path))
        else:
            violations.extend(self.bandit.run(target_path))
            violations.extend(self.semgrep.run(target_path))

        # 3. Phase 4: Offline Reasoning Enhancement
        logger.info(f"Sending {len(violations)} deterministic violations to Local Reasoning Engine...")
        
        enhanced_violations = []
        for v in violations:
            try:
                # Fetch AI Conclusion offline
                v.ai_commentary = self.reasoning_engine.reason(v)
                enhanced_violations.append(v)
            except Exception as e:
                logger.error(f"Failed to enhance violation with Reasoning Engine: {e}")
                enhanced_violations.append(v)

        end_time = time.time()
        duration_sec = round(end_time - start_time, 2)
        logger.info(f"Review completed in {duration_sec}s with {len(enhanced_violations)} total violations.")

        severity_summary = {"High": 0, "Medium": 0, "Low": 0, "Info": 0}
        for v in enhanced_violations:
            sev = v.severity.capitalize()
            if sev in severity_summary:
                severity_summary[sev] += 1
            else:
                severity_summary[sev] = 1

        is_passed = len(enhanced_violations) == 0
        metadata = ReportMetadata(
            project_name=self.organization.name if self.organization else "Unknown",
            repository=target_path,
            guideline_version=self.organization.version if self.organization else "1.0",
            scan_time=datetime.now().isoformat(),
            files_scanned=len(python_files),
            total_violations=len(enhanced_violations),
            severity_summary=severity_summary,
            pass_fail_status="PASSED" if is_passed else "FAILED",
            review_duration=f"{duration_sec} seconds",
            review_version="1.1.0",
            overall_recommendation="YES - Production Ready" if is_passed else "NO - Fix Violations"
        )

        if output_format == "json":
            return self.report_generator.generate_json(enhanced_violations, metadata)
        return self.report_generator.generate_markdown(enhanced_violations, metadata)
