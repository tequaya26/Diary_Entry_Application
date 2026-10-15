import datetime
from pathlib import Path


class DiaryManager:
    """Handles creating, saving, loading, and filtering diary entries."""

    def __init__(self, filepath: str = "diary.txt") -> None:
        self.filepath = Path(filepath)

    def set_filepath(self, filepath: str) -> None:
        """Sets a new diary file path."""
        self.filepath = Path(filepath)

    def add_entry(self, content: str, date: str | None = None) -> None:
        """
        Appends a new entry to the active diary file.
        Format: YYYY-MM-DD | Content
        """
        if not date:
            date = datetime.date.today().isoformat()

        # Sanitize single-line storage format
        cleaned_content = content.replace("\n", " ").strip()
        formatted_entry = f"{date} | {cleaned_content}\n"

        with open(self.filepath, "a", encoding="utf-8") as file:
            file.write(formatted_entry)

    def filter_by_date(self, target_date: str) -> list[str]:
        """
        Reads the diary file and returns entries matching target_date (YYYY-MM-DD).
        """
        if not self.filepath.exists():
            return []

        matching_entries = []
        with open(self.filepath, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue

                parts = line.split(" | ", 1)
                if len(parts) == 2:
                    entry_date, entry_text = parts
                    if entry_date == target_date:
                        matching_entries.append(entry_text)

        return matching_entries

    def get_all_entries(self) -> list[str]:
        """Returns all formatted entries in the current diary file."""
        if not self.filepath.exists():
            return []

        entries = []
        with open(self.filepath, "r", encoding="utf-8") as file:
            for line in file:
                if line.strip():
                    entries.append(line.strip())
        return entries