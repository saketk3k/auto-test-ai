# AutoTestAI

A Proof of Concept (POC) CLI tool that generates automation scripts (Playwright/Python) from natural language requirements using AI simulation (extensible to real LLMs).

## Features

- **Natural Language Input**: Describe your test case in plain English.
- **Code Generation**: Automatically creates a valid Playwright Python script.
- **Simulation Mode**: Works out-of-the-box without API keys for demonstration.
- **Extensible**: Ready for OpenAI/LangChain integration.

## Installation

```bash
pip install -r requirements.txt
playwright install
```

## Usage

```bash
python main.py --description "Login to the portal with valid credentials"
```

Or just run interactive mode:

```bash
python main.py
```

## Example Output

Input: "Search for AI tools on Google"

Generated Code:
```python
import pytest
from playwright.sync_api import sync_playwright

def test_generated_scenario():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        # Generated steps for: Search for AI tools on Google
        page.goto("https://google.com")
        page.fill("textarea[name=q]", "AI tools")
        page.press("textarea[name=q]", "Enter")
        
        browser.close()
```
