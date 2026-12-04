"""Preserved graphics entry point using the current authored-figure renderer."""
from pathlib import Path
import subprocess
import sys
ROOT=Path(__file__).resolve().parents[1]
if __name__=="__main__":
    subprocess.run([sys.executable,str(ROOT/"tools/rebuild_authored_figures.py"),"--ids",'32.1','32.1.1','32.2','32.2.1','32.3','32.3.1'],check=True)
