#!/bin/sh
# One command, from a fresh clone, no conversation needed.
set -e
python3 -m venv .venv
.venv/bin/pip install -q -r requirements.txt
.venv/bin/python evaluate.py
