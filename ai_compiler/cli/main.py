import typer
import os
import sys
import logging
from pathlib import Path
from rich.console import Console
from ai_compiler.policy_engine.engine import PolicyEngine

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
logger = logging.getLogger(__name__)

app = typer.Typer(help="AI Compiler - Enterprise AI Code Review System")
console = Console()

@app.command()
def review(
    target: str = typer.Argument(..., help="Path to file or directory to review"),
    diff: bool = typer.Option(False, "--diff", help="Review only modified files"),
    output: str = typer.Option("markdown", "--output", "-o", help="Output format (markdown or json)"),
    profile: str = typer.Option("ai_compiler/company_profile", "--profile", "-p", help="Path to company profile directory")
):
    """
    Review code against company guidelines.
    """
    if target != "." and not os.path.exists(target):
        console.print(f"[red]Error: Target '{target}' does not exist.[/red]")
        raise typer.Exit(1)

    profile_path = os.path.abspath(profile)
    if not os.path.exists(profile_path):
        console.print(f"[red]Error: Profile path '{profile}' does not exist.[/red]")
        raise typer.Exit(1)

    console.print(f"[green]Starting AI Compiler Review for: {target} (Diff: {diff})[/green]")
    
    engine = PolicyEngine(profile_path)
    report = engine.run_review(target, diff_only=diff, output_format=output)
    
    # Save reports
    with open("ai_compiler_report.md", "w", encoding="utf-8") as f:
        f.write(report if output == "markdown" else engine.run_review(target, "markdown"))
        
    with open("ai_compiler_report.json", "w", encoding="utf-8") as f:
        f.write(report if output == "json" else engine.run_review(target, "json"))
        
    # Only print standard output
    console.print(report)
    console.print("[green]Reports saved to ai_compiler_report.md and ai_compiler_report.json[/green]")

@app.command()
def version():
    """Show the version of the AI Compiler."""
    console.print("AI Compiler v0.1.0")

@app.command()
def doctor():
    """Verify system requirements and installation."""
    console.print("[bold blue]AI Compiler Doctor[/bold blue]")
    
    # Check Python version
    py_version = sys.version_info
    if py_version.major >= 3 and py_version.minor >= 9:
        console.print("[green]v[/green] Python >= 3.9 installed")
    else:
        console.print("[red]x[/red] Python version is too old")

    # Check company profile
    if os.path.exists("ai_compiler/company_profile"):
        console.print("[green]v[/green] Company profile exists")
    else:
        console.print("[red]x[/red] Company profile missing")

    # Check guidelines
    if os.path.exists("ai_compiler/company_profile/guidelines"):
        console.print("[green]v[/green] Guidelines directory exists")
    else:
        console.print("[red]x[/red] Guidelines directory missing")
        
    # Check git repository
    if os.path.exists(".git"):
        console.print("[green]v[/green] Valid Git repository")
    else:
        console.print("[yellow]![/yellow] Not a Git repository (optional)")

if __name__ == "__main__":
    app()
