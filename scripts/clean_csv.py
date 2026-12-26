# mail-pytest-rank (lichen-hunter): Work in progress — mostly for my own workflow.
import csv
import sys

def normalize_row(row: dict[str, str]) -> dict[str, str]:
    return {k.strip(): v.strip() for k, v in row.items()}
