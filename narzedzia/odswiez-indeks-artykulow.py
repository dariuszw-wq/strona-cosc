"""Refresh only the curated sections. Never mix services or forms into guides."""
import runpy
from pathlib import Path

if __name__ == '__main__':
    root = Path(__file__).resolve().parent
    for script in ('portal.py','test-dzialy.py'):
        runpy.run_path(str(root / script), run_name='__main__')
