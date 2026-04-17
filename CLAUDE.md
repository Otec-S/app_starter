# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
# Create and activate virtual environment
uv venv
source .venv/Scripts/activate   # Windows
source .venv/bin/activate        # macOS/Linux

# Install package in development mode
uv pip install -e .

# Start the MCP server
uv run main.py

# Run all tests
uv run pytest

# Run a single test
uv run pytest tests/test_document.py::TestBinaryDocumentToMarkdown::test_binary_document_to_markdown_with_docx
```

## Architecture

This is an **MCP (Model Context Protocol) server** that exposes document-processing tools to AI assistants. The server is built with `FastMCP` from the `mcp` library.

**Entry point:** `main.py` — initializes `FastMCP("docs")` and registers tools via `mcp.tool()(fn)`. To expose a new tool, import the function here and register it.

**Tool implementations:** live in `tools/`. Each tool is a plain Python function with Pydantic `Field` descriptors on parameters and a structured docstring. The function signature + docstring become the MCP tool schema visible to the AI client.

**Tests:** `tests/` uses pytest. Document conversion tests use binary fixture files from `tests/fixtures/` (`mcp_docs.docx`, `mcp_docs.pdf`).

## MCP Tools

### `add` — `tools/math.py` (registered in `main.py`)

Adds two numbers together. Handles integers and floats.

| Parameter | Type | Description |
|-----------|------|-------------|
| `a` | float | First number to add |
| `b` | float | Second number to add |

**Returns:** `float` — sum of `a` and `b`.

**When to use:** Simple addition or precise numerical calculation.

```
add(2, 3)     → 5.0
add(2.5, 3.5) → 6.0
```

---

### `binary_document_to_markdown` — `tools/document.py` (not yet registered)

Converts binary document data to markdown-formatted text using the `markitdown` library. Accepts an in-memory `bytes` object so no temporary files are needed.

| Parameter | Type | Description |
|-----------|------|-------------|
| `binary_data` | bytes | Raw binary content of the document |
| `file_type` | str | File extension hint: `"docx"` or `"pdf"` |

**Returns:** `str` — markdown text extracted from the document.

**Supported formats:** DOCX, PDF (installed via `markitdown[docx,pdf]`).

**To register:** add to `main.py`:
```python
from tools.document import binary_document_to_markdown
mcp.tool()(binary_document_to_markdown)
```

## Adding New Tools

1. Create/edit a file in `tools/`.
2. Define a function with `Field`-annotated parameters and a structured docstring (summary → details → when to use → examples).
3. Register it in `main.py` with `mcp.tool()(my_function)`.
4. Add tests in `tests/` using fixtures if the tool processes files.

Docstring structure required by the project:
```python
def my_tool(
    param: str = Field(description="What this parameter represents"),
) -> str:
    """One-line summary.

    Detailed explanation of what the tool does and how.

    When to use:
    - Situation A
    - Situation B

    Examples:
    >>> my_tool("input")
    "expected output"
    """
```
