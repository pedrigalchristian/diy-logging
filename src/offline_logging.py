"""Print the first three columns of each row in ``logging.csv``.

Used to check a recorded log without a device connected.
"""
import serial
import time
import csv

with open('logging.csv', 'r') as file:
    reader = csv.reader(file, delimiter=',', quotechar='"', quoting=csv.QUOTE_MINIMAL)
    for row in reader:
        print(f"Col 0: {row[0]}", end="\t")
        print(f"Col 1: {row[1]}", end="\t")
        print(f"Col 2: {row[2]}")