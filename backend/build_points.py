"""Muodostaa karttapisteet ja tallentaa ne tiedostoon public/points.json."""
import json
from pathlib import Path

from build_report import DATA_FILE, parse_location, read_rows

ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = ROOT / "public" / "points.json"


def build_points(rows):
    """Palauttaa pisteet ja niiden rivien määrän, joilta puuttuu koordinaatti."""
    points, missing_location = [], 0
    for row in rows:
        location = parse_location(row)
        if location is None:
            missing_location += 1
            continue
        pohj, ita = location
        points.append({"year": int(row["VV"]), "code": row["LAJI"], "pohj": pohj, "ita": ita})
    return points, missing_location


def main():
    rows = read_rows(DATA_FILE)
    points, missing_location = build_points(rows)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(points, f, ensure_ascii=False, separators=(",", ":"))
    print(f"Pisteet kirjoitettu: {OUTPUT_FILE.relative_to(ROOT)} ({len(points)} pistettä, "
          f"{missing_location} ohitettu)")


if __name__ == "__main__":
    main()
