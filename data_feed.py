import time
import random
import csv
from datetime import datetime

# Output file
CSV_FILE = "water_quality_stream.csv"

# Simulation settings
ANOMALY_START = 30      # minute when anomaly starts
ANOMALY_DURATION = 10  # minutes

def generate_normal_data():
    return {
        "pH": round(random.gauss(7.0, 0.2), 2),
        "turbidity": round(random.gauss(1.0, 0.3), 2),  # NTU
        "tds": round(random.gauss(300, 20), 1),        # ppm
        "temperature": round(random.gauss(25, 1), 1)   # °C
    }

def generate_anomaly_data():
    return {
        "pH": round(random.uniform(4.8, 5.5), 2),
        "turbidity": round(random.uniform(8, 15), 2),
        "tds": round(random.uniform(500, 700), 1),
        "temperature": round(random.uniform(28, 32), 1)
    }

# Create CSV with headers
with open(CSV_FILE, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["timestamp", "pH", "turbidity", "tds", "temperature"])

print("Starting real-time water quality data simulation...\n")

minute = 0
while True:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    if ANOMALY_START <= minute < ANOMALY_START + ANOMALY_DURATION:
        data = generate_anomaly_data()
        status = "⚠️ ANOMALY"
    else:
        data = generate_normal_data()
        status = "NORMAL"

    # Print live stream
    print(f"[{timestamp}] {status} | pH={data['pH']} | Turbidity={data['turbidity']} NTU | TDS={data['tds']} ppm | Temp={data['temperature']}°C")

    # Save to CSV
    with open(CSV_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([timestamp, data["pH"], data["turbidity"], data["tds"], data["temperature"]])

    minute += 1
    time.sleep(60)  # simulate 1-minute interval