import argparse
import csv
import glob
import os
import re
import sys
from datetime import datetime

SERIES_SUFFIX = re.compile(r"_(cup|xfinity|truck)\.csv$", re.IGNORECASE)
DATE_PREFIX = re.compile(r"^(\d{2})\.(\d{2})\.(\d{4})_")


def pick_files_with_dialog():
    try:
        import tkinter as tk
        from tkinter import filedialog
    except ImportError:
        sys.exit("No files given and tkinter isn't available for a file picker.\n"
                 "Pass files or folders on the command line instead, e.g.:\n"
                 "    python scrape_drivers.py race_data")
    root = tk.Tk()
    root.withdraw()
    start = os.path.join(os.path.dirname(os.path.abspath(__file__)), "race_data")
    paths = filedialog.askopenfilenames(
        title="Select race CSV files",
        initialdir=start if os.path.isdir(start) else os.getcwd(),
        filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
    )
    root.destroy()
    return list(paths)


def expand_inputs(inputs):
    files = set()
    for item in inputs:
        matches = glob.glob(item) or [item]
        for path in matches:
            if os.path.isdir(path):
                for dirpath, _, names in os.walk(path):
                    for name in names:
                        if name.lower().endswith(".csv"):
                            files.add(os.path.join(dirpath, name))
            elif os.path.isfile(path) and path.lower().endswith(".csv"):
                files.add(path)
            else:
                print(f"Skipping (not a CSV file or folder): {path}", file=sys.stderr)
    return sorted(files)


def race_date(filename):
    m = DATE_PREFIX.match(filename)
    if not m:
        return None
    month, day, year = m.groups()
    try:
        return datetime(int(year), int(month), int(day)).date()
    except ValueError:
        return None


def scrape(files):
    drivers = {}  # name -> info
    skipped = []
    for path in files:
        filename = os.path.basename(path)
        series_match = SERIES_SUFFIX.search(filename)
        series = series_match.group(1).lower() if series_match else "unknown"
        date = race_date(filename)
        try:
            with open(path, newline="", encoding="utf-8-sig") as f:
                reader = csv.DictReader(f)
                if not reader.fieldnames or "driver_name" not in reader.fieldnames:
                    skipped.append(path)
                    continue
                names_in_race = {}
                for row in reader:
                    name = (row.get("driver_name") or "").strip()
                    if name:
                        names_in_race.setdefault(name, set()).add((row.get("driver_id") or "").strip())
        except (OSError, UnicodeDecodeError, csv.Error) as e:
            print(f"Could not read {path}: {e}", file=sys.stderr)
            skipped.append(path)
            continue

        for name, ids in names_in_race.items():
            info = drivers.setdefault(name, {"ids": set(), "races": 0, "series": set(),
                                             "first": None, "last": None})
            info["ids"].update(i for i in ids if i)
            info["races"] += 1
            info["series"].add(series)
            if date:
                if info["first"] is None or date < info["first"]:
                    info["first"] = date
                if info["last"] is None or date > info["last"]:
                    info["last"] = date
    return drivers, skipped


def write_output(drivers, out_path):
    order = {"cup": 0, "xfinity": 1, "truck": 2}
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["driver_name", "driver_ids", "races", "series", "first_race", "last_race"])
        for name in sorted(drivers, key=str.lower):
            info = drivers[name]
            w.writerow([
                name,
                ";".join(sorted(info["ids"], key=lambda x: (len(x), x))),
                info["races"],
                ";".join(sorted(info["series"], key=lambda s: order.get(s, 9))),
                info["first"].strftime("%m.%d.%Y") if info["first"] else "",
                info["last"].strftime("%m.%d.%Y") if info["last"] else "",
            ])


def main():
    parser = argparse.ArgumentParser(description="Collect every unique driver name from race CSVs.")
    parser.add_argument("inputs", nargs="*", help="CSV files, folders, or wildcard patterns. "
                                                  "Leave empty to pick files in a dialog.")
    parser.add_argument("-o", "--output", default="unique_drivers.csv",
                        help="Output CSV path (default: unique_drivers.csv)")
    parser.add_argument("-q", "--quiet", action="store_true", help="Don't print every name")
    args = parser.parse_args()

    inputs = args.inputs or pick_files_with_dialog()
    if not inputs:
        sys.exit("No files selected.")
    files = expand_inputs(inputs)
    if not files:
        sys.exit("No CSV files found in what you selected.")

    drivers, skipped = scrape(files)
    write_output(drivers, args.output)

    if not args.quiet:
        for name in sorted(drivers, key=str.lower):
            print(name)
        print()
    print(f"Read {len(files) - len(skipped)} CSV file(s)"
          + (f", skipped {len(skipped)}" if skipped else "") + ".")
    print(f"Found {len(drivers)} unique driver name(s).")
    print(f"Saved to {os.path.abspath(args.output)}")


if __name__ == "__main__":
    main()
