"""Log CSV rows from a serial device to a file, with optional timestamps.

Reads comma-separated lines from an Arduino (for example the
``ultrasonic`` firmware) and appends them to a CSV file. Press ``s`` to start
recording and ``Esc`` to quit.

Example::

    python src/logger.py -c left right -p /dev/cu.usbmodem12301 --time stopwatch

Requires ``pyserial`` and ``pynput``. On macOS, the terminal needs
Accessibility permission for ``pynput`` to see key presses.
"""
import serial
import csv
import argparse
from pynput import keyboard
from pynput.keyboard import KeyCode
from datetime import datetime, timezone

# TODO: Remove blocking while loop (ln81)
# TODO: Turn timer into a class
#   TODO: Add typing hints
# TODO: Add Keyboard Input to Start and Stop the Collection
# TODO: Append date to output name or an iterator to outputname
# TODO: Perform multiple data collections
# TODO: Add graph visualization


# Keyboard strokes
start_stoke = 's'
end_stroke = 'q'

# Function callables for each time flag option
# date: wall-clock UTC string; unix: epoch seconds; stopwatch: seconds since 's'.
def date_time(date, *args): return date.strftime("%Y-%m-%d %H:%M:%S.%f")
def unix_time(date, *args): return date.timestamp()
def stopwatch_time(date, start): return unix_time(date) - unix_time(start)

# Dictionary of time flag options to function callable
time_options = {"date": date_time,
                "unix": unix_time, 
                "stopwatch": stopwatch_time
                }

# Validate time flag
def validate_time_option(option):
    """argparse type check: accept only keys of ``time_options``."""
    if option in time_options:
        return option
    else:
        raise argparse.ArgumentTypeError(f"Invalid type option for time flag. Use 'date', 'unix', or 'stopwatch'.")

# Parse args
def parse_args():
    """Parse command-line options (columns, output file, port, baud, timing)."""
    parser = argparse.ArgumentParser()

    parser.add_argument("--columns", "-c", nargs="+", type=str, required=True, help="List of column names")
    parser.add_argument("--output", "-o", type=str, default="Output.csv", help="Output file name")
    parser.add_argument("--port", "-p", type=str, default="/dev/cu.usbmodem12301", help="Port")
    parser.add_argument("--baud", "-b", type=int, default=115200, help="Baud Rate")
    parser.add_argument("--timeout", "-t", type=float, default=0.1, help="Timeout. Make at least as long as the sampling rate")
    parser.add_argument("--time", type=validate_time_option, help="Record data using one of the keywords: date, unix, stopwatch")
    parser.add_argument("--print", action="store_true", help="Print data while collecting data. May reduce performance")

    return parser.parse_args()


# Read and Write to File
def main(key: KeyCode) -> None:
    """Key-press handler: on ``s``, read and log serial rows until the port closes.

    Note:
        The read loop blocks the keyboard listener, so ``q`` cannot stop a
        collection once it has started; interrupt with Ctrl+C instead.
    """

    if key == KeyCode.from_char(start_stoke):
        print(f"{key} is pressed. Starting collection now...")

        # Start Timer
        start = datetime.now(timezone.utc)

        # Infinite Loop unless
        while x.isOpen():
            
            # Preprocess the data and time
            data = str(x.readline().decode('utf-8')).rstrip().split(",") 
            now = datetime.now(timezone.utc)

            # Discount empty-string bytes received
            if len(data) and not all(el == "" for el in data):
                with open(args.output, mode='a') as sensor_file:
                    sensor_writer = csv.writer(sensor_file, 
                                            delimiter=',', 
                                            quotechar='"', 
                                            quoting=csv.QUOTE_MINIMAL
                                            )
                    
                    if args.time: data.insert(0, time_options[args.time](now, start)) # Insert from Left
                    if args.print: print(data)
                    sensor_writer.writerow(data)

    # Stop data collection when end_stroke is pressed
    elif key == KeyCode.from_char(end_stroke):
        "Stopping collection..."
        return False
        

def demain(key: KeyCode) -> bool:
    """Key-release handler: returning ``False`` on Esc stops the listener."""
    if key == keyboard.Key.esc:
        "Stopping quitting program..."
        return False


if __name__ == "__main__":

    # Parse arguments
    args = parse_args()

    # Write Column Names as Header
    with open(args.output, mode='a') as sensor_file:
        sensor_writer = csv.writer(sensor_file, 
                                delimiter=',', 
                                quotechar='"', 
                                quoting=csv.QUOTE_MINIMAL
                                )
        args.columns.insert(0, "Time") # Insert Time Column from Ledt
        if args.print: print(args.columns)
        sensor_writer.writerow(args.columns)

    # Initialize Serial
    com = args.port
    baud = args.baud
    x = serial.Serial(com, 
                    baud, 
                    timeout=args.timeout, 
                    inter_byte_timeout=args.timeout
                    )

    with keyboard.Listener(on_press=main, on_release=demain) as listener:
        listener.join()

    

