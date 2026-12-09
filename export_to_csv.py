"""
Export all objects from the Hans Gross Kriminalmuseum archive to CSV format.
Combines data from enhanced_objects_v2.json for maximum information.
"""

import json
import csv
from pathlib import Path
from typing import List, Dict, Any

def flatten_object(obj: Dict[str, Any]) -> Dict[str, str]:
    """Flatten nested object structure for CSV export."""
    flattened = {}

    # Handle all basic fields
    for key, value in obj.items():
        if isinstance(value, list):
            # Convert lists to comma-separated strings
            flattened[key] = ', '.join(str(v) for v in value) if value else ''
        elif isinstance(value, dict):
            # Skip nested dicts (can be extended if needed)
            continue
        elif value is None:
            flattened[key] = ''
        else:
            flattened[key] = str(value)

    return flattened

def export_to_csv(json_file: Path, output_csv: Path):
    """Export JSON data to CSV file."""

    print(f"Loading data from {json_file}...")
    with open(json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)

    print(f"Total objects: {len(data)}")

    if not data:
        print("No data to export!")
        return

    # Flatten all objects
    flattened_data = [flatten_object(obj) for obj in data]

    # Get all unique field names across all objects
    all_fields = set()
    for obj in flattened_data:
        all_fields.update(obj.keys())

    # Sort fields for consistent column order
    fieldnames = sorted(all_fields)

    # Reorder to put most important fields first
    priority_fields = [
        'identifier', 'title', 'container', 'objectClass',
        'historicalYear', 'dateSource', 'createdDate',
        'description', 'fulltext', 'locations',
        'pid', 'model', 'extractionQuality', 'extractedAt',
        'rdf_downloaded', 'tei_downloaded', 'lido_downloaded', 'image_downloaded'
    ]

    # Reorder: priority fields first, then remaining alphabetically
    ordered_fields = []
    for field in priority_fields:
        if field in fieldnames:
            ordered_fields.append(field)
            fieldnames.remove(field)
    ordered_fields.extend(sorted(fieldnames))

    # Write CSV
    print(f"Writing to {output_csv}...")
    with open(output_csv, 'w', newline='', encoding='utf-8-sig') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=ordered_fields, extrasaction='ignore')
        writer.writeheader()
        writer.writerows(flattened_data)

    print(f"Successfully exported {len(data)} objects to {output_csv}")
    print(f"  Total columns: {len(ordered_fields)}")
    print(f"  Columns: {', '.join(ordered_fields[:10])}...")

def main():
    """Main export function."""
    base_dir = Path(__file__).parent

    # Try enhanced_v2 first (has most data), fall back to all_objects.json
    json_files = [
        base_dir / "km_archive" / "metadata" / "enhanced_objects_v2.json",
        base_dir / "km_archive" / "metadata" / "all_objects.json"
    ]

    source_file = None
    for json_file in json_files:
        if json_file.exists():
            source_file = json_file
            break

    if not source_file:
        print("ERROR: No JSON data file found!")
        return

    output_csv = base_dir / "km_archive" / "metadata" / "all_objects_export.csv"

    export_to_csv(source_file, output_csv)

if __name__ == "__main__":
    main()
