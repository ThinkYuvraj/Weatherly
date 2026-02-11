import pandas as pd
import os

def convert_excel_to_csv(excel_file, csv_file):
    """
    Convert Excel file to CSV format.
    """
    try:
        # Read Excel file
        df = pd.read_excel(excel_file)

        # Save as CSV
        df.to_csv(csv_file, index=False)
        print(f"Successfully converted {excel_file} to {csv_file}")

        # Display first few rows
        print("First 5 rows of the dataset:")
        print(df.head())

        return True
    except FileNotFoundError:
        print(f"Error: {excel_file} not found. Please ensure the Excel file exists in the project directory.")
        return False
    except Exception as e:
        print(f"Error converting file: {e}")
        return False

if __name__ == "__main__":
    # Assume the Excel file is named 'delhi_weather.xlsx'
    excel_file = 'delhi_weather.xlsx'
    csv_file = 'delhi_weather_data.csv'

    convert_excel_to_csv(excel_file, csv_file)
