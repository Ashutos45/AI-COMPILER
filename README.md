# AI Compiler – Intelligent AI Code Standards Reviewer

**AI Compiler** is an enterprise-grade, deterministic-first AI Code Reviewer that automatically validates source code against organization-specific coding standards before it is pushed to production. 

It acts as an automated **Engineering Manager**, merging deterministic static analysis (AST parsing, Bandit, Semgrep) with learned legacy repository patterns, and then leverages a **Local Reasoning Engine** to reason about those findings and provide contextual, explainable engineering commentary entirely offline.

---

## 🚀 Key Features

1. **Deterministic First**: The AI Compiler relies heavily on deterministic tools (Python AST, YAML Guideline Matching, Static Analysis). It never hallucinates violations.
2. **Legacy Pattern Engine**: Scans your existing repository to learn conventions (e.g. logging style, naming rules, exception handling) and automatically raises a flag when new code deviates from established norms.
3. **Offline Engineering Manager**: Uses a local decision engine to analyze the context (deterministic findings + YAML guidelines + Legacy Examples) and provides in-depth semantic reasoning, business impact analysis, and specific improvement suggestions.
4. **Local Knowledge Base**: Maintains a robust cache (`.ai_compiler/`) of your repository metrics for fast performance.
5. **CI/CD Ready CLI**: Can easily plug into pre-commit hooks, GitHub Actions, or local CLI workflows without internet access.

---

## 🛠 Architecture

The review pipeline guarantees correctness by following a strict sequential pipeline:
1. **Developer Code** is parsed.
2. **Guideline Loader** reads YAML organization rules.
3. **Static Analysis & Legacy Comparator** run deterministically.
4. **Knowledge Retriever** collects relevant guidelines and legacy examples.
5. **Local Reasoning Engine** builds structured engineering explanations based on category and legacy impact.
6. **Report Generator** outputs standard Markdown/JSON.

---

## 📦 Installation

```bash
git clone <repository>
cd ai_compiler
pip install -e .
```

---

## 💻 CLI Usage

### System Diagnostics
```bash
ai-compiler doctor
ai-compiler version
```

### Run Code Review
```bash
# Review a specific file
ai-compiler review src/payment.py

# Review an entire directory
ai-compiler review src/

# Review only git diffs (CI/CD optimized)
ai-compiler review --diff

# Specify a custom profile directory
ai-compiler review src/ --profile demo/
```

### Generate JSON Report
```bash
ai-compiler review src/ --output json
```

---

## 🧪 Demo Mode

You can run the built-in demo to test the system in under two minutes:
```bash
# On Linux/MacOS
./demo.sh

# On Windows
.\demo.bat
```

The demo checks a `good_code.py` against a `bad_code.py` using custom guidelines stored in `demo/`. The output will be neatly formatted in `ai_compiler_report.md`.

---

## 🔍 Examples

Check out the `examples/` directory for generated sample reports.

- **[Markdown Report Example]**: Shows the dual-layered deterministic + AI Commentary approach.
- **[JSON Report Example]**: Ideal for programmatic CI/CD pipeline integration.

---

## ⚠️ Known Limitations
- The AST Scanner currently only fully supports **Python**.
- Very large projects may take time during the initial legacy scan (results are cached afterwards).

## 🔮 Future Scope
- **Multi-language Support** (Go, TypeScript).
- **Auto-Fix PR Generation** (directly create fixes in GitHub).
