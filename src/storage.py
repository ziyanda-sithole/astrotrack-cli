import csv
import os
from datetime import datetime

class DataStorage:
    """Handles exporting processed data to local files."""

    @staticmethod
    def export_to_csv(data):
        if not data:
            return False

        # Generate a unique filename using the current timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"neo_report_{timestamp}.csv"

        # Create an 'exports' directory if it doesn't exist to keep things tidy
        os.makedirs("exports", exist_ok=True)
        filepath = os.path.join("exports", filename)

        try:
            # The keys of our dictionaries (Date, Name, etc.) become the CSV column headers
            headers = data[0].keys()

            with open(filepath, mode='w', newline='', encoding='utf-8') as file:
                writer = csv.DictWriter(file, fieldnames=headers)
                writer.writeheader()
                writer.writerows(data)
            
            return filepath
        except Exception as e:
            print(f"Error saving file: {e}")
            return None