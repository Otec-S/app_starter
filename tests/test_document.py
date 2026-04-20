import os
from pathlib import Path
import pytest
from tools.document import binary_document_to_markdown, document_path_to_markdown


class TestBinaryDocumentToMarkdown:
    # Define fixture paths
    FIXTURES_DIR = os.path.join(os.path.dirname(__file__), "fixtures")
    DOCX_FIXTURE = os.path.join(FIXTURES_DIR, "mcp_docs.docx")
    PDF_FIXTURE = os.path.join(FIXTURES_DIR, "mcp_docs.pdf")

    def test_fixture_files_exist(self):
        """Verify test fixtures exist."""
        assert os.path.exists(self.DOCX_FIXTURE), (
            f"DOCX fixture not found at {self.DOCX_FIXTURE}"
        )
        assert os.path.exists(self.PDF_FIXTURE), (
            f"PDF fixture not found at {self.PDF_FIXTURE}"
        )

    def test_binary_document_to_markdown_with_docx(self):
        """Test converting a DOCX document to markdown."""
        # Read binary content from the fixture
        with open(self.DOCX_FIXTURE, "rb") as f:
            docx_data = f.read()

        # Call function
        result = binary_document_to_markdown(docx_data, "docx")

        # Basic assertions to check the conversion was successful
        assert isinstance(result, str)
        assert len(result) > 0
        # Check for typical markdown formatting - this will depend on your actual test file
        assert "#" in result or "-" in result or "*" in result

    def test_binary_document_to_markdown_with_pdf(self):
        """Test converting a PDF document to markdown."""
        # Read binary content from the fixture
        with open(self.PDF_FIXTURE, "rb") as f:
            pdf_data = f.read()

        # Call function
        result = binary_document_to_markdown(pdf_data, "pdf")

        # Basic assertions to check the conversion was successful
        assert isinstance(result, str)
        assert len(result) > 0
        # Check for typical markdown formatting - this will depend on your actual test file
        assert "#" in result or "-" in result or "*" in result


class TestDocumentPathToMarkdown:
    FIXTURES_DIR = os.path.join(os.path.dirname(__file__), "fixtures")
    DOCX_FIXTURE = os.path.join(FIXTURES_DIR, "mcp_docs.docx")
    PDF_FIXTURE = os.path.join(FIXTURES_DIR, "mcp_docs.pdf")

    # --- Happy path ---

    def test_docx_returns_nonempty_string(self):
        result = document_path_to_markdown(self.DOCX_FIXTURE)
        assert isinstance(result, str)
        assert len(result) > 0

    def test_pdf_returns_nonempty_string(self):
        result = document_path_to_markdown(self.PDF_FIXTURE)
        assert isinstance(result, str)
        assert len(result) > 0

    def test_accepts_pathlib_path(self):
        result = document_path_to_markdown(Path(self.DOCX_FIXTURE))
        assert isinstance(result, str)
        assert len(result) > 0

    # --- Content validation ---

    def test_docx_content_matches_binary_conversion(self):
        with open(self.DOCX_FIXTURE, "rb") as f:
            binary_data = f.read()
        expected = binary_document_to_markdown(binary_data, "docx")
        assert document_path_to_markdown(self.DOCX_FIXTURE) == expected

    def test_pdf_content_matches_binary_conversion(self):
        with open(self.PDF_FIXTURE, "rb") as f:
            binary_data = f.read()
        expected = binary_document_to_markdown(binary_data, "pdf")
        assert document_path_to_markdown(self.PDF_FIXTURE) == expected

    # --- Error cases ---

    def test_nonexistent_file_raises_file_not_found(self):
        with pytest.raises(FileNotFoundError):
            document_path_to_markdown("/nonexistent/path/file.docx")

    def test_unsupported_extension_raises_value_error(self, tmp_path):
        bad_ext = tmp_path / "image.jpg"
        bad_ext.write_bytes(b"fake image data")
        with pytest.raises(ValueError):
            document_path_to_markdown(str(bad_ext))

    def test_directory_path_raises_error(self):
        with pytest.raises(OSError):
            document_path_to_markdown(self.FIXTURES_DIR)

    def test_corrupted_file_returns_string(self, tmp_path):
        # markitdown handles corrupted files gracefully rather than raising
        bad_file = tmp_path / "bad.docx"
        bad_file.write_bytes(b"this is not a valid docx file")
        result = document_path_to_markdown(str(bad_file))
        assert isinstance(result, str)
