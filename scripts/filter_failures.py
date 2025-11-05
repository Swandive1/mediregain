import argparse
import json
import csv
import sys

# These are the original headers your main script needs for input.
REQUIRED_HEADERS = ["Item No.", "Item Desc", "Vendor No", "Vendor Name"]

def filter_jsonl_failures(input_path, output_path):
    """
    Reads a JSONL file from a previous run, filters for items that were
    'not_found' or had an 'error', and writes them to a new CSV input file.
    """
    failures = []
    print(f"Reading results from '{input_path}'...")

    try:
        with open(input_path, 'r', encoding='utf-8') as f:
            for line in f:
                try:
                    data = json.loads(line)
                    # We retry anything that wasn't a clear success.
                    # The first script marked success as just 'found'.
                    if data.get('status') != 'found':
                        # Re-create the original input row for the scraper.
                        row_to_retry = {h: data.get(h, '') for h in REQUIRED_HEADERS}
                        failures.append(row_to_retry)
                except json.JSONDecodeError:
                    print(f"Warning: Skipping malformed line in {input_path}")
                    continue
    except FileNotFoundError:
        sys.exit(f"ERROR: Input file not found: '{input_path}'")

    if not failures:
        print("No failures found to retry. Exiting.")
        return

    print(f"Found {len(failures)} items to retry.")
    print(f"Writing new input file to '{output_path}'...")

    # Write the new CSV file for the next run.
    with open(output_path, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=REQUIRED_HEADERS)
        writer.writeheader()
        writer.writerows(failures)

    print("Done. You can now use this new CSV as input for the main scraper.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Filter failed items from a JSONL result file into a new CSV for retrying.")
    parser.add_argument("--input", required=True, help="Path to the JSONL file from the first run (e.g., products.jsonl).")
    parser.add_argument("--output", required=True, help="Path for the new output CSV file (e.g., failures_to_retry.csv).")
    args = parser.parse_args()

    filter_jsonl_failures(args.input, args.output)