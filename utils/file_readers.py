import csv
from core.exceptions import DataFileNotFound


def read_csv(path):
    try:
        with open(path, newline="") as f:
            return list(csv.DictReader(f))
    except FileNotFoundError:
        raise DataFileNotFound(f"{path} not found")


def read_text(path):
    try:
        with open(path) as f:
            return f.read().splitlines()
    except FileNotFoundError:
        raise DataFileNotFound(f"{path} not found")
