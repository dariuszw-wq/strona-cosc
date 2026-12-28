# Compatibility entry point for the News Room publication job.
from pathlib import Path
import runpy
if __name__ == '__main__':
    runpy.run_path(str(Path(__file__).with_name('portal.py')),run_name='__main__')
