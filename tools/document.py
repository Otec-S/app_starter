from markitdown import MarkItDown, StreamInfo
from io import BytesIO
from pathlib import Path
from pydantic import Field

SUPPORTED_EXTENSIONS = {".pdf", ".docx"}


def binary_document_to_markdown(binary_data: bytes, file_type: str) -> str:
    """Converts binary document data to markdown-formatted text."""
    md = MarkItDown()
    file_obj = BytesIO(binary_data)
    stream_info = StreamInfo(extension=file_type)
    result = md.convert(file_obj, stream_info=stream_info)
    return result.text_content


def document_path_to_markdown(
    file_path: str = Field(description="Path to a PDF or DOCX file (absolute or relative)"),
) -> str:
    """Convert a PDF or DOCX file to markdown-formatted text.

    Reads the file at the given path, detects its format from the extension,
    and returns the full text content as markdown.

    When to use:
    - When you have a local file path to a PDF or DOCX document
    - When you need to extract readable text from a document on disk

    When not to use:
    - When you already have the file contents as bytes — use binary_document_to_markdown instead
    - For unsupported formats such as .txt, .pptx, .xlsx, etc.

    Examples:
    >>> document_path_to_markdown("docs/report.pdf")
    "# Report\\n\\nContent of the report..."
    >>> document_path_to_markdown("/absolute/path/to/file.docx")
    "# Document\\n\\nContent..."
    """
    path = Path(file_path)
    ext = path.suffix.lower()

    if ext not in SUPPORTED_EXTENSIONS:
        raise ValueError(
            f"Unsupported file type '{ext}'. Supported formats: {', '.join(sorted(SUPPORTED_EXTENSIONS))}"
        )

    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    binary_data = path.read_bytes()
    return binary_document_to_markdown(binary_data, ext.lstrip("."))
