"""Preserved graphics entry point using the current authored-figure renderer."""
from pathlib import Path
import subprocess
import sys
ROOT=Path(__file__).resolve().parents[1]
if __name__=="__main__":
    subprocess.run([sys.executable,str(ROOT/"tools/rebuild_authored_figures.py"),"--ids",'33.5.1'],check=True)
