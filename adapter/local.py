"""Run the pinned local engine, never importing project modules as the CLI."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from hn.__main__ import main
main()
