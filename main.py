import typer
import os
import time
from rich.console import Console
from rich.syntax import Syntax

app = typer.Typer()
console = Console()

TEMPLATE_PLAYWRIGHT = """
import pytest
from playwright.sync_api import sync_playwright

def test_generated_scenario():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        # Generated steps for: {description}
        {steps_code}
        
        browser.close()
"""

def mock_llm_generation(description: str) -> str:
    """
    Simulates an LLM response for demo purposes.
    In a real scenario, this would call OpenAI/Anthropic/Ollama APIs.
    """
    if "login" in description.lower():
        return """
        page.goto("https://example.com/login")
        page.fill("#username", "demo_user")
        page.fill("#password", "secret_pass")
        page.click("button[type=submit]")
        page.wait_for_selector(".dashboard-welcome")
        assert page.is_visible(".dashboard-welcome")
        """
    elif "search" in description.lower():
        return """
        page.goto("https://example.com/")
        page.fill("input[name=q]", "AI DevOps tools")
        page.press("input[name=q]", "Enter")
        page.wait_for_selector("#results")
        assert "AI" in page.title()
        """
    else:
        return """
        # logic for: generic action
        page.goto("https://example.com")
        assert page.title() == "Example Domain"
        """

@app.command()
def generate(
    description: str = typer.Option(..., prompt="Describe the test case", help="Natural language description of the test case"),
    output: str = typer.Option("generated_test.py", help="Output file name"),
    use_llm: bool = typer.Option(False, help="Set to True to use real OpenAI API (requires OPENAI_API_KEY env var)")
):
    """
    Generates a Playwright test script from a natural language description.
    """
    console.print(f"[bold blue]Processing Request:[/bold blue] {description}")
    
    with console.status("[bold green]Generating code...[/bold green]", spinner="dots"):
        time.sleep(1.5) # Simulate processing time
        
        if use_llm and os.getenv("OPENAI_API_KEY"):
            # Placeholder for real API call
            # response = openai.ChatCompletion.create(...)
            # steps_code = response.choices[0].message.content
            steps_code = "# Real LLM integration would go here.\n        # utilizing mock for now.\n" + mock_llm_generation(description)
        else:
            steps_code = mock_llm_generation(description)
            if use_llm:
                console.print("[yellow]Warning: OPENAI_API_KEY not found. Using simulation mode.[/yellow]")

    final_code = TEMPLATE_PLAYWRIGHT.format(description=description, steps_code=steps_code.strip())
    
    with open(output, "w") as f:
        f.write(final_code)
    
    console.print(f"[bold green]Success![/bold green] Test generated at [underline]{output}[/underline]")
    
    # Preview
    syntax = Syntax(final_code, "python", theme="monokai", line_numbers=True)
    console.print(syntax)

if __name__ == "__main__":
    app()
