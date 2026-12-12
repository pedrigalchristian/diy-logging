# diy-logging

A do-it-yourself data logger: an Arduino streams sensor readings over USB
serial as comma-separated values, and a Python script on the computer saves
them to a CSV file with timestamps. The example firmware reads two
ultrasonic distance sensors.

## Repository layout

```
.
├── platformio.ini          # Arduino Uno project; one env per src/main-<env>.cpp
├── src/
│   ├── main-ultrasonic.cpp # Firmware: two HC-SR04 sensors -> "cm1,cm2" every 50 ms
│   ├── logger.py           # Main logger: serial -> CSV with column names and timestamps
│   ├── ReadSerial.py       # Minimal logger (start/stop handshake, fixed port)
│   ├── offline_logging.py  # Print a saved logging.csv
│   └── main.cpp            # PlatformIO starter sketch (not built)
├── Output.csv              # Sample log from logger.py (unix time, cm1, cm2)
├── SensorData.csv          # Sample log
└── logging.csv             # Sample input for offline_logging.py
```

## 1. Flash the firmware

Install [PlatformIO](https://platformio.org/). Wire the sensors as defined at
the top of `src/main-ultrasonic.cpp` (sensor 1: trigger 13, echo 12;
sensor 2: trigger 10, echo 9), then:

```bash
pio run -e ultrasonic -t upload
```

## 2. Record data

```bash
python -m venv .venv && source .venv/bin/activate
pip install pyserial pynput

python src/logger.py -c left_cm right_cm -p /dev/cu.usbmodem12301 --time stopwatch --print
```

Press `s` to start recording. Stop with Ctrl+C (the `q` key cannot interrupt
a running collection yet). Rows are appended to `Output.csv` by default.

| Option | Default | Meaning |
|---|---|---|
| `-c, --columns` | required | Column names written as the header (a `Time` column is added first) |
| `-o, --output` | `Output.csv` | File to append to |
| `-p, --port` | `/dev/cu.usbmodem12301` | Serial port (`ls /dev/cu.*` on macOS) |
| `-b, --baud` | `115200` | Baud rate; must match the firmware |
| `-t, --timeout` | `0.1` | Serial read timeout in seconds |
| `--time` | none | Timestamp format: `date`, `unix`, or `stopwatch` |
| `--print` | off | Echo each row to the terminal |

On macOS, give your terminal Accessibility permission (System Settings →
Privacy & Security) so `pynput` can read key presses.

## Adding a sensor

Create `src/main-<name>.cpp` that prints one comma-separated line per
sample, add `[env:<name>]` to `platformio.ini`, and pass matching column
names to `logger.py`.

## Author

Christian Pedrigal
