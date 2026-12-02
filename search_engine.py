from pathlib import Path

class TextSearchEngine:
    """Simple offline, case-insensitive line search for UTF-8 text files."""

    def __init__(self, file_path):
        self.file_path = Path(file_path)
        self.lines = []

    def load(self):
        if not self.file_path.exists():
            self.file_path.parent.mkdir(parents=True, exist_ok=True)
            self.file_path.write_text(
                "Text Finder is ready. Add your own sentences to this file, one sentence per line.\n",
                encoding="utf-8"
            )
        # utf-8-sig also handles text files saved with a UTF-8 BOM.
        text = self.file_path.read_text(encoding="utf-8-sig")
        self.lines = [line.strip() for line in text.splitlines() if line.strip()]
        return len(self.lines)

    def search(self, query):
        needle = query.casefold()
        if not needle:
            return []
        return [line for line in self.lines if needle in line.casefold()]
