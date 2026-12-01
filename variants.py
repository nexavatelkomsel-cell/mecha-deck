"""Public fictional layout catalog; no client data."""
import json
from pathlib import Path
ROWS = json.loads((Path(__file__).parent / 'catalog.json').read_text())
SHELL_BG = [('mesh', 'Mesh gradient', 'Quiet data backdrop'), ('contour', 'Contour lines', 'Narrative backdrop'), ('grid', 'Grid + ribbon', 'Analytical backdrop'), ('band', 'Header band', 'Section backdrop'), ('photo', 'Geometry veil', 'Original architectural SVG backdrop')]
VARIANTS = {}
for row in ROWS:
    if '-v' in row['id']:
        VARIANTS.setdefault(row['family'], []).append(row)
