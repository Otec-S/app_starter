from markitdown import MarkItDown, StreamInfo
from io import BytesIO
from pathlib import Path
from pydantic import Field

SUPPORTED_EXTENSIONS = {"docx", "pdf"}


def binary_document_to_markdown(binary_data: bytes, file_type: str) -> str:
    """Converts binary document data to markdown-formatted text."""
    md = MarkItDown()
    file_obj = BytesIO(binary_data)
    stream_info = StreamInfo(extension=file_type)
    result = md.convert(file_obj, stream_info=stream_info)
    return result.text_content


def document_path_to_markdown(
    path: str | Path = Field(description="Path to a DOCX or PDF file"),
) -> str:
    """Convert a document file to markdown-formatted text.

    Reads a DOCX or PDF file from the given path and returns its contents
    as markdown text. The file extension determines the conversion format.

    When to use:
    - When you have a local file path to a document and need its text content
    - When processing DOCX or PDF files on disk

    Examples:
    >>> document_path_to_markdown("report.pdf")
    "# Report\\n\\nContent..."
    >>> document_path_to_markdown("notes.docx")
    "# Notes\\n\\nContent..."
    """
    path = Path(path)

    if not path.exists():
        raise FileNotFoundError(f"No such file: '{path}'")

    if path.is_dir():
        raise IsADirectoryError(f"Path is a directory, not a file: '{path}'")

    ext = path.suffix.lstrip(".").lower()
    if ext not in SUPPORTED_EXTENSIONS:
        raise ValueError(
            f"Unsupported file extension '.{ext}'. Supported: {SUPPORTED_EXTENSIONS}"
        )

    binary_data = path.read_bytes()
    return binary_document_to_markdown(binary_data, ext)
