#!/usr/bin/env python3
"""
The Microwave's Best Excuse - Competition Entry (Python 3, standard library only)
"""

import os
from pathlib import Path

def generate_excuse() -> str:
    # Deadpan first-person excuse from a non-heating spinning microwave
    return "Your leftover lasagna is still frozen solid, but I’m keeping the glass tray spinning to provide ambient entertainment while you rethink dinner.\n"

def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    
    output_file = output_dir / "entry.txt"
    excuse = generate_excuse()
    
    output_file.write_text(excuse, encoding="utf-8")

if __name__ == "__main__":
    main()
