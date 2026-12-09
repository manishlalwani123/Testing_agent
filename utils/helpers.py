import csv
import os


def save_results_to_csv(results):
    os.makedirs("reports", exist_ok=True)

    file_path = "reports/link_test_results.csv"

    if not results:
        print("No results to save.")
        return

    with open(file_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=results[0].keys()
        )

        writer.writeheader()
        writer.writerows(results)

    print(f"\nCSV Report saved: {file_path}")