import datetime
from diary import DiaryManager


def get_valid_date(prompt: str) -> str:
    """Prompts the user for a valid YYYY-MM-DD date or defaults to today."""
    while True:
        user_input = input(prompt).strip()
        if not user_input:
            return datetime.date.today().isoformat()
        try:
            parsed_date = datetime.date.fromisoformat(user_input)
            return parsed_date.isoformat()
        except ValueError:
            print("Invalid date format. Please use YYYY-MM-DD (e.g., 2026-10-08).")


def main() -> None:
    diary = DiaryManager()
    print("=== Personal Diary Application ===")

    while True:
        print(f"\nActive File: [{diary.filepath.resolve()}]")
        print("1. Add a new diary entry")
        print("2. Filter entries by date")
        print("3. View all entries")
        print("4. Change / Load diary file")
        print("5. Exit")

        choice = input("\nSelect an option (1-5): ").strip()

        if choice == "1":
            date_str = get_valid_date(
                "Enter entry date (YYYY-MM-DD) [Press Enter for today]: "
            )
            content = input("Enter your diary entry: ").strip()
            if content:
                diary.add_entry(content, date_str)
                print("Entry saved successfully.")
            else:
                print("Entry cannot be empty.")

        elif choice == "2":
            filter_date = get_valid_date("Enter date to filter (YYYY-MM-DD): ")
            results = diary.filter_by_date(filter_date)

            print(f"\n--- Entries for {filter_date} ---")
            if results:
                for idx, text in enumerate(results, start=1):
                    print(f"{idx}. {text}")
            else:
                print("No entries found for this date.")

        elif choice == "3":
            entries = diary.get_all_entries()
            print(f"\n--- All Entries ({diary.filepath.name}) ---")
            if entries:
                for entry in entries:
                    print(entry)
            else:
                print("Diary is empty or file does not exist.")

        elif choice == "4":
            new_path = input("Enter the file path to load/use: ").strip()
            if new_path:
                diary.set_filepath(new_path)
                print(f"Switched diary file to '{new_path}'.")

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()