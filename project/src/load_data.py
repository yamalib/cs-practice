def load_sales(filepath: str) -> list[dict]:
    records = []
    with open(filepath, encoding="utf-8") as file:
        header_line = ""
        for line in file:
            clean_line = line.strip()
            if not clean_line:
                continue

            if header_line == "":
                header_line = clean_line
                headers = header_line.split(",")
                continue

            parts = clean_line.split(",")
            if len(parts) != len(headers):
                continue

            try:
                row = {}
                for i in range(len(headers)):
                    row[headers[i]] = parts[i]

                row["Unit price"] = float(row["Unit price"])
                row["Quantity"] = int(row["Quantity"])
                row["Total"] = float(row["Total"])
                records.append(row)
            except ValueError:
                continue

    return records
