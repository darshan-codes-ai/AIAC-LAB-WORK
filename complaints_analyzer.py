from pathlib import Path


COMPLAINTS_FILE = Path(__file__).with_name("complaints.txt")


def analyze_complaints(file_path):
    complaint_counts = {}
    total_complaints = 0

    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            complaint = line.strip()
            if not complaint:
                continue

            total_complaints += 1
            complaint_counts[complaint] = complaint_counts.get(complaint, 0) + 1

    return total_complaints, complaint_counts


def main():
    total_complaints, complaint_counts = analyze_complaints(COMPLAINTS_FILE)
    print(f"Total complaints: {total_complaints}")

    if not complaint_counts:
        print("No complaints found.")
        return

    print("\nUnique complaints sorted by occurrence count:")
    sorted_complaints = sorted(
        complaint_counts.items(), key=lambda item: item[1], reverse=True
    )
    for complaint, count in sorted_complaints:
        print(f"{count} occurrence(s): {complaint}")


if __name__ == "__main__":
    main()
