# Embedded Sensor Data Analyzer (Python)

A lightweight Python utility designed to parse, validate, and summarize raw telemetry data from microcontroller sensors. 

## Key Features
- **Anomaly Filtering:** Automatically flags voltage spikes or sensor dropouts outside safe hardware thresholds.
- **Statistical Summary:** Calculates mean, peak, and minimum operating values using Python's built-in `statistics` module.
- **Clean Type Hinting:** Built with Python type annotations and modular functions for easy integration into larger IoT pipelines.

## How to Run
```bash
python analyzer.py
