## AI Compiler Report

**Project Name:** Acme Corp Demo
**Repository:** demo/bad_code.py
**Guideline Version:** 1.0.0
**Scan Time:** 2026-07-01T02:08:14.713276
**Files Scanned:** 1
**Total Violations:** 7
**Severity Summary:** {"High": 5, "Medium": 2, "Low": 0, "Info": 0}
**Status:** [FAILED]
**Review Duration:** 8.38 seconds
**Review Version:** 1.1.0

### Overall Recommendation
**NO - Fix Violations**

---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `demo/bad_code.py` (Line 1)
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
> **Evidence:** File: demo/bad_code.py at Line: 1
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-001: Use Structured Logging
- **Severity:** High
- **Category:** Documentation
- **File:** `demo/bad_code.py` (Line 8)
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
> **Evidence:** File: demo/bad_code.py at Line: 8
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### G-002: Catch Specific Exceptions
- **Severity:** Medium
- **Category:** Error Handling
- **File:** `demo/bad_code.py` (Line 5)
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
> **Evidence:** File: demo/bad_code.py at Line: 5
> **Suggested Improvement:** Align with organization standards.
> **AI Confidence:** 1.0


---
### L-001: Legacy Pattern Violation: Structured Logging
- **Severity:** High
- **Category:** Project Convention
- **File:** `demo/bad_code.py` (Line 9)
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
> **Evidence:** File: demo/bad_code.py at Line: 9
> **Suggested Improvement:** Replace print() with logger.
> **AI Confidence:** 0.99


---
### L-001: Legacy Pattern Violation: Structured Logging
- **Severity:** High
- **Category:** Project Convention
- **File:** `demo/bad_code.py` (Line 4)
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
> **Evidence:** File: demo/bad_code.py at Line: 4
> **Suggested Improvement:** Replace print() with logger.
> **AI Confidence:** 0.99


---
### L-001: Legacy Pattern Violation: Structured Logging
- **Severity:** High
- **Category:** Project Convention
- **File:** `demo/bad_code.py` (Line 6)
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
> **Evidence:** File: demo/bad_code.py at Line: 6
> **Suggested Improvement:** Replace print() with logger.
> **AI Confidence:** 0.99


---
### L-002: Legacy Pattern Violation: Naming Convention
- **Severity:** Medium
- **Category:** Project Convention
- **File:** `demo/bad_code.py` (Line 8)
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
> **Evidence:** File: demo/bad_code.py at Line: 8
> **Suggested Improvement:** Rename the function to follow snake_case.
> **AI Confidence:** 1.0

