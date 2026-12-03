import csv
import json
from pathlib import Path


def convert_csv_to_json(input_file, output_file, delimiter=","):
    with open(input_file, encoding="utf-8-sig", newline="") as file:
        records = list(csv.DictReader(file, delimiter=delimiter))

    result = json.dumps(records, ensure_ascii=False, indent=4)
    with open(output_file, "w", encoding="utf-8") as file:
        file.write(result)
    return result


if __name__ == "__main__":
    folder = Path(__file__).parent
    print(convert_csv_to_json(folder / "input.csv", folder / "output.json"))
