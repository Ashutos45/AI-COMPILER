## AI Compiler Report

**Project Name:** Acme Corp Demo
**Repository:** .
**Guideline Version:** 1.0.0
**Scan Time:** 2026-07-01T10:04:05.424201
**Files Scanned:** 39
**Total Violations:** 49
**Severity Summary:** {"High": 46, "Medium": 3, "Low": 0, "Info": 0}
**Status:** [FAILED]
**Review Duration:** 9.52 seconds
**Review Version:** 1.1.0

### Overall Recommendation
**NO - Fix Violations**

---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `.\test_target.py` (Line 1)
- **Description:** Function 'this_is_a_bad_function' is missing a docstring.
- **Reason:** Company standards require all public functions to include documentation.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This code violates the 'Use Structured Logging' guideline.
Company standards require all public functions to include documentation.

Business Impact: Potential Technical Debt
Security Impact: Unknown
Maintainability: Potential Code Smell
> **Evidence:** File: .\test_target.py at Line: 1
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-002: Catch Specific Exceptions
- **Severity:** Medium
- **Category:** Error Handling
- **File:** `.\test_target.py` (Line 4)
- **Description:** Bare except clause detected.
- **Reason:** Catching all exceptions can mask critical errors and makes debugging harder.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Warning: Refactor Suggested
> **Reasoning:** This code violates the 'Catch Specific Exceptions' guideline.
Catching all exceptions can mask critical errors and makes debugging harder.

Business Impact: Masked Critical Application Failures
Security Impact: Medium (Unpredictable States)
Maintainability: Difficult Debugging
> **Evidence:** File: .\test_target.py at Line: 4
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### L-001: Legacy Pattern Violation: Structured Logging
- **Severity:** High
- **Category:** Project Convention
- **File:** `.\test_target.py` (Line 5)
- **Violated Pattern:** Structured Logging (94% Coverage)
- **Description:** Used print() instead of the established structured logging.
- **Reason:** Existing production services consistently use logger.
- **Recommended Fix:** Replace print() with logger.
- **Example:** Representative File: .\ai_compiler\cli\main.py
- **Confidence:** 0.94

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This project consistently adheres to Structured Logging (94% Coverage).
This implementation deviates from the legacy baseline. Existing production services consistently use logger.

Business Impact: Inconsistent Codebase / Reduced Team Productivity
Security Impact: Low
Maintainability: Breaks Repository Patterns
> **Evidence:** File: .\test_target.py at Line: 5
> **Suggested Improvement:** Replace print() with logger.
> **AI Confidence:** 0.99


---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `.\ai_compiler\ast_engine\python_engine.py` (Line 9)
- **Description:** Function 'parse_file' is missing a docstring.
- **Reason:** Company standards require all public functions to include documentation.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This code violates the 'Use Structured Logging' guideline.
Company standards require all public functions to include documentation.

Business Impact: Potential Technical Debt
Security Impact: Unknown
Maintainability: Potential Code Smell
> **Evidence:** File: .\ai_compiler\ast_engine\python_engine.py at Line: 9
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `.\ai_compiler\ast_engine\python_engine.py` (Line 20)
- **Description:** Function 'extract_functions' is missing a docstring.
- **Reason:** Company standards require all public functions to include documentation.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This code violates the 'Use Structured Logging' guideline.
Company standards require all public functions to include documentation.

Business Impact: Potential Technical Debt
Security Impact: Unknown
Maintainability: Potential Code Smell
> **Evidence:** File: .\ai_compiler\ast_engine\python_engine.py at Line: 20
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `.\ai_compiler\ast_engine\python_engine.py` (Line 23)
- **Description:** Function 'extract_async_functions' is missing a docstring.
- **Reason:** Company standards require all public functions to include documentation.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This code violates the 'Use Structured Logging' guideline.
Company standards require all public functions to include documentation.

Business Impact: Potential Technical Debt
Security Impact: Unknown
Maintainability: Potential Code Smell
> **Evidence:** File: .\ai_compiler\ast_engine\python_engine.py at Line: 23
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `.\ai_compiler\ast_engine\python_engine.py` (Line 26)
- **Description:** Function 'extract_classes' is missing a docstring.
- **Reason:** Company standards require all public functions to include documentation.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This code violates the 'Use Structured Logging' guideline.
Company standards require all public functions to include documentation.

Business Impact: Potential Technical Debt
Security Impact: Unknown
Maintainability: Potential Code Smell
> **Evidence:** File: .\ai_compiler\ast_engine\python_engine.py at Line: 26
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `.\ai_compiler\ast_engine\python_engine.py` (Line 29)
- **Description:** Function 'extract_imports' is missing a docstring.
- **Reason:** Company standards require all public functions to include documentation.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This code violates the 'Use Structured Logging' guideline.
Company standards require all public functions to include documentation.

Business Impact: Potential Technical Debt
Security Impact: Unknown
Maintainability: Potential Code Smell
> **Evidence:** File: .\ai_compiler\ast_engine\python_engine.py at Line: 29
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `.\ai_compiler\ast_engine\python_engine.py` (Line 32)
- **Description:** Function 'extract_decorators' is missing a docstring.
- **Reason:** Company standards require all public functions to include documentation.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This code violates the 'Use Structured Logging' guideline.
Company standards require all public functions to include documentation.

Business Impact: Potential Technical Debt
Security Impact: Unknown
Maintainability: Potential Code Smell
> **Evidence:** File: .\ai_compiler\ast_engine\python_engine.py at Line: 32
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `.\ai_compiler\ast_engine\python_engine.py` (Line 39)
- **Description:** Function 'extract_context_managers' is missing a docstring.
- **Reason:** Company standards require all public functions to include documentation.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This code violates the 'Use Structured Logging' guideline.
Company standards require all public functions to include documentation.

Business Impact: Potential Technical Debt
Security Impact: Unknown
Maintainability: Potential Code Smell
> **Evidence:** File: .\ai_compiler\ast_engine\python_engine.py at Line: 39
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `.\ai_compiler\ast_engine\python_engine.py` (Line 42)
- **Description:** Function 'extract_globals' is missing a docstring.
- **Reason:** Company standards require all public functions to include documentation.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This code violates the 'Use Structured Logging' guideline.
Company standards require all public functions to include documentation.

Business Impact: Potential Technical Debt
Security Impact: Unknown
Maintainability: Potential Code Smell
> **Evidence:** File: .\ai_compiler\ast_engine\python_engine.py at Line: 42
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `.\ai_compiler\ast_engine\python_engine.py` (Line 45)
- **Description:** Function 'extract_lambdas' is missing a docstring.
- **Reason:** Company standards require all public functions to include documentation.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This code violates the 'Use Structured Logging' guideline.
Company standards require all public functions to include documentation.

Business Impact: Potential Technical Debt
Security Impact: Unknown
Maintainability: Potential Code Smell
> **Evidence:** File: .\ai_compiler\ast_engine\python_engine.py at Line: 45
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `.\ai_compiler\ast_engine\python_engine.py` (Line 48)
- **Description:** Function 'extract_try_excepts' is missing a docstring.
- **Reason:** Company standards require all public functions to include documentation.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This code violates the 'Use Structured Logging' guideline.
Company standards require all public functions to include documentation.

Business Impact: Potential Technical Debt
Security Impact: Unknown
Maintainability: Potential Code Smell
> **Evidence:** File: .\ai_compiler\ast_engine\python_engine.py at Line: 48
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `.\ai_compiler\git_integration\scanner.py` (Line 18)
- **Description:** Function 'get_modified_files' is missing a docstring.
- **Reason:** Company standards require all public functions to include documentation.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This code violates the 'Use Structured Logging' guideline.
Company standards require all public functions to include documentation.

Business Impact: Potential Technical Debt
Security Impact: Unknown
Maintainability: Potential Code Smell
> **Evidence:** File: .\ai_compiler\git_integration\scanner.py at Line: 18
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `.\ai_compiler\guideline_loader\loader.py` (Line 10)
- **Description:** Function 'load_organization' is missing a docstring.
- **Reason:** Company standards require all public functions to include documentation.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This code violates the 'Use Structured Logging' guideline.
Company standards require all public functions to include documentation.

Business Impact: Potential Technical Debt
Security Impact: Unknown
Maintainability: Potential Code Smell
> **Evidence:** File: .\ai_compiler\guideline_loader\loader.py at Line: 10
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `.\ai_compiler\guideline_loader\loader.py` (Line 18)
- **Description:** Function 'load_all_guidelines' is missing a docstring.
- **Reason:** Company standards require all public functions to include documentation.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This code violates the 'Use Structured Logging' guideline.
Company standards require all public functions to include documentation.

Business Impact: Potential Technical Debt
Security Impact: Unknown
Maintainability: Potential Code Smell
> **Evidence:** File: .\ai_compiler\guideline_loader\loader.py at Line: 18
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `.\ai_compiler\knowledge_base\interface.py` (Line 7)
- **Description:** Function 'load' is missing a docstring.
- **Reason:** Company standards require all public functions to include documentation.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This code violates the 'Use Structured Logging' guideline.
Company standards require all public functions to include documentation.

Business Impact: Potential Technical Debt
Security Impact: Unknown
Maintainability: Potential Code Smell
> **Evidence:** File: .\ai_compiler\knowledge_base\interface.py at Line: 7
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `.\ai_compiler\knowledge_base\interface.py` (Line 11)
- **Description:** Function 'save' is missing a docstring.
- **Reason:** Company standards require all public functions to include documentation.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This code violates the 'Use Structured Logging' guideline.
Company standards require all public functions to include documentation.

Business Impact: Potential Technical Debt
Security Impact: Unknown
Maintainability: Potential Code Smell
> **Evidence:** File: .\ai_compiler\knowledge_base\interface.py at Line: 11
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `.\ai_compiler\knowledge_base\interface.py` (Line 15)
- **Description:** Function 'get_pattern' is missing a docstring.
- **Reason:** Company standards require all public functions to include documentation.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This code violates the 'Use Structured Logging' guideline.
Company standards require all public functions to include documentation.

Business Impact: Potential Technical Debt
Security Impact: Unknown
Maintainability: Potential Code Smell
> **Evidence:** File: .\ai_compiler\knowledge_base\interface.py at Line: 15
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `.\ai_compiler\knowledge_base\local_store.py` (Line 17)
- **Description:** Function 'load' is missing a docstring.
- **Reason:** Company standards require all public functions to include documentation.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This code violates the 'Use Structured Logging' guideline.
Company standards require all public functions to include documentation.

Business Impact: Potential Technical Debt
Security Impact: Unknown
Maintainability: Potential Code Smell
> **Evidence:** File: .\ai_compiler\knowledge_base\local_store.py at Line: 17
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `.\ai_compiler\knowledge_base\local_store.py` (Line 34)
- **Description:** Function 'save' is missing a docstring.
- **Reason:** Company standards require all public functions to include documentation.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This code violates the 'Use Structured Logging' guideline.
Company standards require all public functions to include documentation.

Business Impact: Potential Technical Debt
Security Impact: Unknown
Maintainability: Potential Code Smell
> **Evidence:** File: .\ai_compiler\knowledge_base\local_store.py at Line: 34
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `.\ai_compiler\knowledge_base\local_store.py` (Line 48)
- **Description:** Function 'get_pattern' is missing a docstring.
- **Reason:** Company standards require all public functions to include documentation.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This code violates the 'Use Structured Logging' guideline.
Company standards require all public functions to include documentation.

Business Impact: Potential Technical Debt
Security Impact: Unknown
Maintainability: Potential Code Smell
> **Evidence:** File: .\ai_compiler\knowledge_base\local_store.py at Line: 48
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `.\ai_compiler\legacy_engine\scanner.py` (Line 19)
- **Description:** Function 'scan' is missing a docstring.
- **Reason:** Company standards require all public functions to include documentation.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This code violates the 'Use Structured Logging' guideline.
Company standards require all public functions to include documentation.

Business Impact: Potential Technical Debt
Security Impact: Unknown
Maintainability: Potential Code Smell
> **Evidence:** File: .\ai_compiler\legacy_engine\scanner.py at Line: 19
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `.\ai_compiler\parser\interface.py` (Line 9)
- **Description:** Function 'parse_file' is missing a docstring.
- **Reason:** Company standards require all public functions to include documentation.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This code violates the 'Use Structured Logging' guideline.
Company standards require all public functions to include documentation.

Business Impact: Potential Technical Debt
Security Impact: Unknown
Maintainability: Potential Code Smell
> **Evidence:** File: .\ai_compiler\parser\interface.py at Line: 9
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `.\ai_compiler\policy_engine\engine.py` (Line 42)
- **Description:** Function 'run_review' is missing a docstring.
- **Reason:** Company standards require all public functions to include documentation.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This code violates the 'Use Structured Logging' guideline.
Company standards require all public functions to include documentation.

Business Impact: Potential Technical Debt
Security Impact: Unknown
Maintainability: Potential Code Smell
> **Evidence:** File: .\ai_compiler\policy_engine\engine.py at Line: 42
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `.\ai_compiler\report_generator\generator.py` (Line 21)
- **Description:** Function 'generate_json' is missing a docstring.
- **Reason:** Company standards require all public functions to include documentation.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This code violates the 'Use Structured Logging' guideline.
Company standards require all public functions to include documentation.

Business Impact: Potential Technical Debt
Security Impact: Unknown
Maintainability: Potential Code Smell
> **Evidence:** File: .\ai_compiler\report_generator\generator.py at Line: 21
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `.\ai_compiler\report_generator\generator.py` (Line 28)
- **Description:** Function 'generate_markdown' is missing a docstring.
- **Reason:** Company standards require all public functions to include documentation.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This code violates the 'Use Structured Logging' guideline.
Company standards require all public functions to include documentation.

Business Impact: Potential Technical Debt
Security Impact: Unknown
Maintainability: Potential Code Smell
> **Evidence:** File: .\ai_compiler\report_generator\generator.py at Line: 28
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `.\ai_compiler\retriever\retriever.py` (Line 10)
- **Description:** Function 'retrieve_patterns' is missing a docstring.
- **Reason:** Company standards require all public functions to include documentation.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This code violates the 'Use Structured Logging' guideline.
Company standards require all public functions to include documentation.

Business Impact: Potential Technical Debt
Security Impact: Unknown
Maintainability: Potential Code Smell
> **Evidence:** File: .\ai_compiler\retriever\retriever.py at Line: 10
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `.\ai_compiler\static_analysis\runners.py` (Line 10)
- **Description:** Function 'run' is missing a docstring.
- **Reason:** Company standards require all public functions to include documentation.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This code violates the 'Use Structured Logging' guideline.
Company standards require all public functions to include documentation.

Business Impact: Potential Technical Debt
Security Impact: Unknown
Maintainability: Potential Code Smell
> **Evidence:** File: .\ai_compiler\static_analysis\runners.py at Line: 10
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `.\ai_compiler\static_analysis\runners.py` (Line 44)
- **Description:** Function 'run' is missing a docstring.
- **Reason:** Company standards require all public functions to include documentation.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This code violates the 'Use Structured Logging' guideline.
Company standards require all public functions to include documentation.

Business Impact: Potential Technical Debt
Security Impact: Unknown
Maintainability: Potential Code Smell
> **Evidence:** File: .\ai_compiler\static_analysis\runners.py at Line: 44
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `.\ai_compiler\violation_engine\legacy_comparator.py` (Line 11)
- **Description:** Function 'compare' is missing a docstring.
- **Reason:** Company standards require all public functions to include documentation.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This code violates the 'Use Structured Logging' guideline.
Company standards require all public functions to include documentation.

Business Impact: Potential Technical Debt
Security Impact: Unknown
Maintainability: Potential Code Smell
> **Evidence:** File: .\ai_compiler\violation_engine\legacy_comparator.py at Line: 11
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `.\ai_compiler\violation_engine\rule_engine.py` (Line 11)
- **Description:** Function 'analyze_file' is missing a docstring.
- **Reason:** Company standards require all public functions to include documentation.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This code violates the 'Use Structured Logging' guideline.
Company standards require all public functions to include documentation.

Business Impact: Potential Technical Debt
Security Impact: Unknown
Maintainability: Potential Code Smell
> **Evidence:** File: .\ai_compiler\violation_engine\rule_engine.py at Line: 11
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `.\demo\bad_code.py` (Line 1)
- **Description:** Function 'connect_to_database' is missing a docstring.
- **Reason:** Company standards require all public functions to include documentation.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This code violates the 'Use Structured Logging' guideline.
Company standards require all public functions to include documentation.

Business Impact: Potential Technical Debt
Security Impact: Unknown
Maintainability: Potential Code Smell
> **Evidence:** File: .\demo\bad_code.py at Line: 1
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `.\demo\bad_code.py` (Line 8)
- **Description:** Function 'SomeBadCamelCase' is missing a docstring.
- **Reason:** Company standards require all public functions to include documentation.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This code violates the 'Use Structured Logging' guideline.
Company standards require all public functions to include documentation.

Business Impact: Potential Technical Debt
Security Impact: Unknown
Maintainability: Potential Code Smell
> **Evidence:** File: .\demo\bad_code.py at Line: 8
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-002: Catch Specific Exceptions
- **Severity:** Medium
- **Category:** Error Handling
- **File:** `.\demo\bad_code.py` (Line 5)
- **Description:** Bare except clause detected.
- **Reason:** Catching all exceptions can mask critical errors and makes debugging harder.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Warning: Refactor Suggested
> **Reasoning:** This code violates the 'Catch Specific Exceptions' guideline.
Catching all exceptions can mask critical errors and makes debugging harder.

Business Impact: Masked Critical Application Failures
Security Impact: Medium (Unpredictable States)
Maintainability: Difficult Debugging
> **Evidence:** File: .\demo\bad_code.py at Line: 5
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### L-001: Legacy Pattern Violation: Structured Logging
- **Severity:** High
- **Category:** Project Convention
- **File:** `.\demo\bad_code.py` (Line 9)
- **Violated Pattern:** Structured Logging (94% Coverage)
- **Description:** Used print() instead of the established structured logging.
- **Reason:** Existing production services consistently use logger.
- **Recommended Fix:** Replace print() with logger.
- **Example:** Representative File: .\ai_compiler\cli\main.py
- **Confidence:** 0.94

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This project consistently adheres to Structured Logging (94% Coverage).
This implementation deviates from the legacy baseline. Existing production services consistently use logger.

Business Impact: Inconsistent Codebase / Reduced Team Productivity
Security Impact: Low
Maintainability: Breaks Repository Patterns
> **Evidence:** File: .\demo\bad_code.py at Line: 9
> **Suggested Improvement:** Replace print() with logger.
> **AI Confidence:** 0.99


---
### L-001: Legacy Pattern Violation: Structured Logging
- **Severity:** High
- **Category:** Project Convention
- **File:** `.\demo\bad_code.py` (Line 4)
- **Violated Pattern:** Structured Logging (94% Coverage)
- **Description:** Used print() instead of the established structured logging.
- **Reason:** Existing production services consistently use logger.
- **Recommended Fix:** Replace print() with logger.
- **Example:** Representative File: .\ai_compiler\cli\main.py
- **Confidence:** 0.94

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This project consistently adheres to Structured Logging (94% Coverage).
This implementation deviates from the legacy baseline. Existing production services consistently use logger.

Business Impact: Inconsistent Codebase / Reduced Team Productivity
Security Impact: Low
Maintainability: Breaks Repository Patterns
> **Evidence:** File: .\demo\bad_code.py at Line: 4
> **Suggested Improvement:** Replace print() with logger.
> **AI Confidence:** 0.99


---
### L-001: Legacy Pattern Violation: Structured Logging
- **Severity:** High
- **Category:** Project Convention
- **File:** `.\demo\bad_code.py` (Line 6)
- **Violated Pattern:** Structured Logging (94% Coverage)
- **Description:** Used print() instead of the established structured logging.
- **Reason:** Existing production services consistently use logger.
- **Recommended Fix:** Replace print() with logger.
- **Example:** Representative File: .\ai_compiler\cli\main.py
- **Confidence:** 0.94

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This project consistently adheres to Structured Logging (94% Coverage).
This implementation deviates from the legacy baseline. Existing production services consistently use logger.

Business Impact: Inconsistent Codebase / Reduced Team Productivity
Security Impact: Low
Maintainability: Breaks Repository Patterns
> **Evidence:** File: .\demo\bad_code.py at Line: 6
> **Suggested Improvement:** Replace print() with logger.
> **AI Confidence:** 0.99


---
### L-002: Legacy Pattern Violation: Naming Convention
- **Severity:** Medium
- **Category:** Project Convention
- **File:** `.\demo\bad_code.py` (Line 8)
- **Violated Pattern:** Naming Convention (100% Coverage)
- **Description:** Function 'SomeBadCamelCase' violates the established snake_case naming convention.
- **Reason:** The repository predominantly uses snake_case for functions.
- **Recommended Fix:** Rename the function to follow snake_case.
- **Example:** Representative File: .\temp_test_violating.py
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Warning: Refactor Suggested
> **Reasoning:** This project consistently adheres to Naming Convention (100% Coverage).
This implementation deviates from the legacy baseline. The repository predominantly uses snake_case for functions.

Business Impact: Inconsistent Codebase / Reduced Team Productivity
Security Impact: Low
Maintainability: Breaks Repository Patterns
> **Evidence:** File: .\demo\bad_code.py at Line: 8
> **Suggested Improvement:** Rename the function to follow snake_case.
> **AI Confidence:** 1.0


---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `.\tests\test_core.py` (Line 6)
- **Description:** Function 'test_guideline_loader' is missing a docstring.
- **Reason:** Company standards require all public functions to include documentation.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This code violates the 'Use Structured Logging' guideline.
Company standards require all public functions to include documentation.

Business Impact: Potential Technical Debt
Security Impact: Unknown
Maintainability: Potential Code Smell
> **Evidence:** File: .\tests\test_core.py at Line: 6
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `.\tests\test_core.py` (Line 18)
- **Description:** Function 'test_policy_engine_finds_violations' is missing a docstring.
- **Reason:** Company standards require all public functions to include documentation.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This code violates the 'Use Structured Logging' guideline.
Company standards require all public functions to include documentation.

Business Impact: Potential Technical Debt
Security Impact: Unknown
Maintainability: Potential Code Smell
> **Evidence:** File: .\tests\test_core.py at Line: 18
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `.\tests\test_core.py` (Line 35)
- **Description:** Function 'test_empty_file' is missing a docstring.
- **Reason:** Company standards require all public functions to include documentation.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This code violates the 'Use Structured Logging' guideline.
Company standards require all public functions to include documentation.

Business Impact: Potential Technical Debt
Security Impact: Unknown
Maintainability: Potential Code Smell
> **Evidence:** File: .\tests\test_core.py at Line: 35
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `.\tests\test_core.py` (Line 48)
- **Description:** Function 'test_syntax_error_file' is missing a docstring.
- **Reason:** Company standards require all public functions to include documentation.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This code violates the 'Use Structured Logging' guideline.
Company standards require all public functions to include documentation.

Business Impact: Potential Technical Debt
Security Impact: Unknown
Maintainability: Potential Code Smell
> **Evidence:** File: .\tests\test_core.py at Line: 48
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `.\tests\test_core.py` (Line 62)
- **Description:** Function 'test_nested_and_async_functions' is missing a docstring.
- **Reason:** Company standards require all public functions to include documentation.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This code violates the 'Use Structured Logging' guideline.
Company standards require all public functions to include documentation.

Business Impact: Potential Technical Debt
Security Impact: Unknown
Maintainability: Potential Code Smell
> **Evidence:** File: .\tests\test_core.py at Line: 62
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `.\tests\test_core.py` (Line 79)
- **Description:** Function 'test_invalid_yaml' is missing a docstring.
- **Reason:** Company standards require all public functions to include documentation.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This code violates the 'Use Structured Logging' guideline.
Company standards require all public functions to include documentation.

Business Impact: Potential Technical Debt
Security Impact: Unknown
Maintainability: Potential Code Smell
> **Evidence:** File: .\tests\test_core.py at Line: 79
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `.\tests\test_core.py` (Line 94)
- **Description:** Function 'test_ast_extractions' is missing a docstring.
- **Reason:** Company standards require all public functions to include documentation.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This code violates the 'Use Structured Logging' guideline.
Company standards require all public functions to include documentation.

Business Impact: Potential Technical Debt
Security Impact: Unknown
Maintainability: Potential Code Smell
> **Evidence:** File: .\tests\test_core.py at Line: 94
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `.\tests\test_core.py` (Line 114)
- **Description:** Function 'test_cli' is missing a docstring.
- **Reason:** Company standards require all public functions to include documentation.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This code violates the 'Use Structured Logging' guideline.
Company standards require all public functions to include documentation.

Business Impact: Potential Technical Debt
Security Impact: Unknown
Maintainability: Potential Code Smell
> **Evidence:** File: .\tests\test_core.py at Line: 114
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `.\tests\test_reasoning.py` (Line 5)
- **Description:** Function 'test_reasoning_engine_security' is missing a docstring.
- **Reason:** Company standards require all public functions to include documentation.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This code violates the 'Use Structured Logging' guideline.
Company standards require all public functions to include documentation.

Business Impact: Potential Technical Debt
Security Impact: Unknown
Maintainability: Potential Code Smell
> **Evidence:** File: .\tests\test_reasoning.py at Line: 5
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `.\tests\test_reasoning.py` (Line 28)
- **Description:** Function 'test_reasoning_engine_convention' is missing a docstring.
- **Reason:** Company standards require all public functions to include documentation.
- **Recommended Fix:** 
- **Example:**
```python

```
- **Confidence:** 1.0

#### Engineering Manager Commentary
> **Decision:** Mandatory Fix Required
> **Reasoning:** This code violates the 'Use Structured Logging' guideline.
Company standards require all public functions to include documentation.

Business Impact: Potential Technical Debt
Security Impact: Unknown
Maintainability: Potential Code Smell
> **Evidence:** File: .\tests\test_reasoning.py at Line: 28
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0

