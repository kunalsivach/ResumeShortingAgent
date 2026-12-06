from pathlib import Path

import fitz


def extract_resumes(folder_path: str) -> list[dict[str, str]]:
    """Extract text from PDF files in a folder and its subfolders."""
    folder = Path(folder_path).expanduser().resolve()
    if not folder.is_dir():
        raise NotADirectoryError(f"Resume folder does not exist: {folder}")

    resumes = []
    for file_path in sorted(folder.rglob("*")):
        if not file_path.is_file() or file_path.suffix.lower() != ".pdf":
            continue

        with fitz.open(file_path) as document:
            text = "\n".join(page.get_text() for page in document)

        resumes.append(
            {
                "text": text,
                "file_path": str(file_path.resolve()),
            }
        )

    return resumes
