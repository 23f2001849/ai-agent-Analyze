import csv
import json

def analyze_data(file_path):
    total_revenue = 0
    try:
        with open(file_path, 'r') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                try:
                    total_revenue += float(row['revenue'])
                except ValueError:
                    print(f"Skipping row due to invalid revenue value: {row}")
    except FileNotFoundError:
        print(f"Error: The file {file_path} was not found.")
        return None
    except Exception as e:
        print(f"An error occurred while reading the CSV: {e}")
        return None

    result = {"total_revenue": total_revenue}
    return result

if __name__ == "__main__":
    analysis_results = analyze_data('data.csv')
    if analysis_results:
        with open('result.json', 'w') as jsonfile:
            json.dump(analysis_results, jsonfile, indent=4)
        print("Analysis complete. result.json generated.")
    else:
        print("Analysis failed. result.json not generated.")
