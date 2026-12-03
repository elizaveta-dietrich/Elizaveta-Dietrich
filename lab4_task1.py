import json
from pathlib import Path


def task() -> float:
    input_file = Path(__file__).with_name("input.json")
    with input_file.open(encoding="utf-8-sig") as file:
        records = json.load(file)

    total = sum(record["score"] * record["weight"] for record in records)
    return round(float(total), 3)


if __name__ == "__main__":
    print(task())
