# Jal Suraksha AI – Water Quality Monitoring System

Jal Suraksha AI is an **AI & IoT-based water quality monitoring system** designed to provide **real-time detection of water contamination** using sensor data and intelligent anomaly detection algorithms. The project focuses on early warning and prevention of water-related health and environmental hazards, especially in urban and rural Indian contexts.

---

## 🚨 Problem Statement

Water contamination due to sewage inflow, industrial discharge, and chemical spills is often detected **too late** because water quality testing is:

* Manual and infrequent
* Labor-intensive
* Reactive rather than preventive

Delayed detection leads to **public health risks**, fish die-offs, and unsafe drinking water. There is a strong need for an **automated, continuous, and intelligent monitoring system**.

---

## 💡 Solution Overview

Jal Suraksha AI continuously monitors water parameters such as:

* pH
* Turbidity
* Total Dissolved Solids (TDS)
* Temperature

The system uses **AI-based anomaly detection** to identify abnormal patterns in water quality and triggers alerts instantly when contamination is suspected.

For hackathon and demo purposes, the system supports **simulated sensor data**, making it fast to deploy without hardware dependencies.

---

## 🧠 Key Features

* 📡 Real-time water quality monitoring
* 🤖 AI-powered anomaly detection
* 📊 Time-series analysis of sensor data
* 🚨 Instant alert generation on contamination
* 🧪 Rule-based + ML-based detection
* 🌍 Scalable for lakes, rivers, wells, and water tanks

---

## 🏗️ System Architecture

```
[ Sensor Data / Simulation ]
            ↓
[ Data Ingestion Layer ]
            ↓
[ AI Anomaly Detection Engine ]
            ↓
[ Alert & Logging System ]
            ↓
[ Dashboard / Console Output ]
```

---

## ⚙️ Technology Stack

### Software

* Python
* Pandas, NumPy
* Scikit-learn (Isolation Forest / One-Class SVM)
* Matplotlib / Seaborn (visualization)
* Flask (optional dashboard)

### Hardware (Optional)

* Arduino / ESP32
* pH Sensor
* Turbidity Sensor
* TDS Sensor
* Temperature Sensor

---

## 📊 AI & Detection Logic

### Rule-Based Detection

Water quality thresholds based on BIS/WHO standards:

* pH safe range: **6.5 – 8.5**
* Turbidity spike detection
* Sudden TDS variation

### AI-Based Detection

* Isolation Forest for multivariate anomaly detection
* Trained on **normal water behavior**
* Flags statistically rare contamination patterns

---

## 🔔 Alert Mechanism

When contamination is detected:

* Console alert is triggered
* Timestamped anomaly log is stored
* Parameters causing the alert are highlighted

Example:

```
🚨 ALERT: Water Quality Anomaly Detected
Time: 14:32
Reason:
- pH dropped below safe range
- Turbidity increased abnormally
```

---

## 📈 Demo Strategy

1. Generate normal water quality data
2. Inject contamination events artificially
3. AI model detects anomalies in real time
4. Alerts and visual plots demonstrate detection

This approach allows realistic demos **without physical sensors**.

---

## 📂 Project Structure

```
jal-suraksha-ai-monitoring-system/
│
├── data/
│   └── simulated_water_data.csv
├── src/
│   ├── data_generator.py
│   ├── anomaly_detection.py
│   ├── alert_system.py
│   └── visualization.py
├── requirements.txt
├── README.md
└── demo.py
```

---

## 🌍 Impact & Use Cases

* Early warning for water contamination
* Prevents waterborne diseases
* Supports government water monitoring programs
* Suitable for rural wells and urban lakes
* Enables continuous monitoring instead of periodic testing

---

## 🚀 Future Enhancements

* Real sensor integration with IoT devices
* SMS/Email alert integration
* Predictive forecasting of contamination
* Cloud deployment with real-time dashboards
* Mobile app for authorities

---

## 🏆 Hackathon Readiness

* High social impact
* AI-driven decision making
* Scalable and cost-effective
* Easy to demo and explain

---

## 👤 Author

**[Caleb Chandrasekar](https://www.github.com/calebjubal)**
B.Tech CSE | AI & ML

**[Sahil Raj](https://www.github.com/thesahilraj)**
B.Tech CSE | Cybersecurity

**[Parth Khandelwal](https://www.github.com/parthkhxndelwal)**
B.Tech CSE | Web Development

---

> *Jal Suraksha AI – Protecting Water. Protecting Lives.*
