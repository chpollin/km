"""
Export RAW data from Hans Gross Kriminalmuseum for text extraction demonstration.
Simple export: Identifier | Title | Text (full text without formatting)
"""

import json
import csv
from pathlib import Path
from xml.etree import ElementTree as ET

def extract_tei_fulltext(tei_file: Path) -> str:
    """Extract complete fulltext from TEI Karteikarte as plain text block."""
    try:
        tree = ET.parse(tei_file)
        root = tree.getroot()
        ns = {'tei': 'http://www.tei-c.org/ns/1.0'}

        # Get the body element which contains all content
        body = root.find('.//tei:body', ns)
        if body is not None:
            # Extract all text from body, concatenating everything
            fulltext = ''.join(body.itertext()).strip()
            # Clean up multiple whitespaces and newlines
            fulltext = ' '.join(fulltext.split())
            return fulltext

    except Exception as e:
        print(f"Error parsing {tei_file}: {e}")

    return ''

def extract_lido_description(lido_file: Path) -> str:
    """Extract description text from LIDO Object."""
    try:
        tree = ET.parse(lido_file)
        root = tree.getroot()
        ns = {'lido': 'http://www.lido-schema.org'}

        # Primary: Try to find displaySubject with label="description"
        desc_elem = root.find('.//lido:displaySubject[@lido:label="description"]', ns)
        if desc_elem is not None and desc_elem.text:
            return desc_elem.text.strip()

        # Fallback: Try to find object description with type="condition" (simple text)
        desc_elem = root.find('.//lido:objectDescriptionSet[@lido:type="condition"]/lido:descriptiveNoteValue', ns)
        if desc_elem is not None and desc_elem.text:
            return desc_elem.text.strip()

        # Last fallback: extract object type/classification
        obj_type = root.find('.//lido:objectWorkTypeWrap/lido:objectWorkType/lido:term', ns)
        if obj_type is not None and obj_type.text:
            return obj_type.text.strip()

    except Exception as e:
        print(f"Error parsing {lido_file}: {e}")

    return ''

def create_raw_csv(json_file: Path, archive_dir: Path, output_csv: Path):
    """Create simple CSV: Identifier | Title | Text"""

    print(f"Loading metadata from {json_file}...")
    with open(json_file, 'r', encoding='utf-8') as f:
        metadata = json.load(f)

    print(f"Processing {len(metadata)} objects...")

    rows = []

    for i, obj in enumerate(metadata):
        if (i + 1) % 500 == 0:
            print(f"  Processed {i + 1}/{len(metadata)}...")

        identifier = obj.get('identifier', '')
        title = obj.get('title', '')
        text = ''

        # Extract fulltext based on object type
        if obj.get('container') == 'karteikarten' and obj.get('tei_downloaded'):
            # Extract fulltext from TEI Karteikarte
            # Replace : with _ for filename (o:km.1 -> o_km.1)
            identifier_clean = identifier.replace(':', '_')
            tei_file = archive_dir / 'karteikarten' / 'tei' / f'{identifier_clean}.tei.xml'

            if tei_file.exists():
                text = extract_tei_fulltext(tei_file)
            else:
                print(f"  Warning: TEI file not found: {tei_file}")

        elif obj.get('container') == 'objekte' and obj.get('lido_downloaded'):
            # Extract description from LIDO Object
            # Replace : with _ for filename (o:km.10000 -> o_km.10000)
            identifier_clean = identifier.replace(':', '_')
            lido_file = archive_dir / 'objekte' / 'lido' / f'{identifier_clean}.lido.xml'

            if lido_file.exists():
                text = extract_lido_description(lido_file)
            else:
                print(f"  Warning: LIDO file not found: {lido_file}")

        rows.append({
            'Identifier': identifier,
            'Title': title,
            'Text': text
        })

    # Write CSV with simple 3 columns
    print(f"Writing to {output_csv}...")
    with open(output_csv, 'w', newline='', encoding='utf-8-sig') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=['Identifier', 'Title', 'Text'])
        writer.writeheader()
        writer.writerows(rows)

    print(f"Successfully exported {len(rows)} objects")
    print(f"  Columns: Identifier | Title | Text")
    print(f"  File size: {output_csv.stat().st_size / 1024 / 1024:.1f} MB")

def main():
    base_dir = Path(__file__).parent
    archive_dir = base_dir / 'km_archive'

    # Use all_objects.json (no pre-processing)
    json_file = archive_dir / 'metadata' / 'all_objects.json'

    if not json_file.exists():
        print(f"ERROR: {json_file} not found!")
        return

    output_csv = archive_dir / 'metadata' / 'raw_data_export.csv'

    create_raw_csv(json_file, archive_dir, output_csv)

    print(f"\nDone! Raw data exported to: {output_csv}")

if __name__ == "__main__":
    main()
