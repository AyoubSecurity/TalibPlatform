#!/bin/bash
# Run the Quran Viewer application

cd "$(dirname "$0")"
source venv/bin/activate
python3 quran_viewer.py
