import statistics
from typing import List, Dict

def analyze_sensor_readings(readings: List[float], min_threshold: float, max_threshold: float) -> Dict:
    """
    Analyzes raw telemetry/sensor readings from an embedded device,
    filters out hardware noise/anomalies, and returns key metrics.
    """
    if not readings:
        return {"error": "No sensor readings provided."}

    valid_readings = []
    anomalies = []

    for value in readings:
        if min_threshold <= value <= max_threshold:
            valid_readings.append(value)
        else:
            anomalies.append(value)

    if not valid_readings:
        return {"error": "All readings fell outside safe operating thresholds."}

    return {
        "total_samples": len(readings),
        "valid_samples": len(valid_readings),
        "anomalies_detected": anomalies,
        "average_value": round(statistics.mean(valid_readings), 2),
        "peak_value": max(valid_readings),
        "lowest_value": min(valid_readings)
    }

if __name__ == "__main__":
    # Simulated voltage readings (in Volts) from a 5V microcontroller sensor
    sample_voltage_data = [4.95, 5.01, 4.98, 12.4, 5.02, -0.5, 4.99, 5.00]
    
    report = analyze_sensor_readings(
        readings=sample_voltage_data,
        min_threshold=4.5,
        max_threshold=5.5
    )
    
    print("--- Embedded Sensor Telemetry Report ---")
    for key, val in report.items():
        print(f"{key.replace('_', ' ').title()}: {val}")
