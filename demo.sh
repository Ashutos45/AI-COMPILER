#!/bin/bash

echo "=============================================="
echo "AI Compiler Demo"
echo "=============================================="
echo ""

echo "[1] Checking system readiness..."
ai-compiler doctor
echo ""

echo "[2] Reviewing bad_code.py..."
ai-compiler review demo/bad_code.py --profile demo/
echo ""

echo "[3] Reviewing good_code.py..."
ai-compiler review demo/good_code.py --profile demo/
echo ""

echo "=============================================="
echo "Demo completed."
echo "Check ai_compiler_report.md for the generated output!"
echo "=============================================="
