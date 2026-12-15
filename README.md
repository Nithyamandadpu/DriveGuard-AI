# 🚗 DriveGuard AI
### AI-Powered Vehicle Health Monitoring System

## 📌 Project Overview

DriveGuard AI is a machine-learning-based vehicle health monitoring prototype designed to identify unusual patterns in vehicle sensor readings.

It uses an Isolation Forest algorithm to analyse sensor data and detect potential anomalies.

The project includes a Python-based machine learning model, an interactive Streamlit dashboard, and a local sensor communication prototype.

## 🎯 Objectives

- Monitor vehicle sensor readings.
- Detect unusual sensor patterns using machine learning.
- Display analysis through an interactive dashboard.
- Allow users to download sensor reports.
- Demonstrate local sensor-data communication.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Isolation Forest
- Streamlit
- Matplotlib
- Seaborn
- Joblib
- Socket Programming

## 📊 Sensor Parameters

The project analyses five sensor parameters:

1. Engine Temperature
2. Engine RPM
3. Oil Pressure
4. Fuel Rate
5. Vibration

## 🤖 Machine Learning Algorithm

**Isolation Forest**

Isolation Forest is an unsupervised machine learning algorithm used for anomaly detection.

It identifies unusual observations by isolating data points that differ from normal patterns.

## 📁 Project Structure

```text
DriveGuard-AI/
│
├── data/
│   └── vehicle_data.csv
│
├── models/
│   └── driveguard_model.pkl
│
├── qnx/
│
├── generate_data.py
├── train_model.py
├── dashboard.py
├── receiver.py
├── test_sender.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Move into the project directory:

```bash
cd DriveGuard-AI
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

## ▶️ How to Run

### Step 1: Generate the dataset

```bash
python generate_data.py
```

### Step 2: Train the machine learning model

```bash
python train_model.py
```

### Step 3: Launch the dashboard

```bash
python -m streamlit run dashboard.py
```

Open the local URL displayed in your terminal.

### Step 4: Test local communication

Open a separate terminal and start the receiver:

```bash
python receiver.py
```

Open another terminal and run:

```bash
python test_sender.py
```

## 📈 Dashboard Features

- Vehicle sensor input interface
- AI-based anomaly detection
- Vehicle health analysis
- Sensor readings visualization
- CSV report download

## 🧪 Dataset

This prototype uses synthetically generated vehicle sensor readings.

The generated dataset is intended for educational development and testing. It does not represent validated real-world vehicle diagnostic data.

## 🔌 QNX Integration

The project is designed with a potential QNX sensor-publisher component in mind.

Actual QNX integration requires a QNX development environment, compilation, and testing on a supported QNX target. It is not yet claimed as completed.

## ⚠️ Limitations

- Uses synthetic sensor data.
- Model predictions are not validated against real vehicle failures.
- Not intended for real-world vehicle safety decisions.
- Requires further testing with real sensor data and hardware.

## 🚀 Future Enhancements

- Integrate real vehicle sensors.
- Complete QNX-based sensor communication.
- Improve anomaly detection using real-world datasets.
- Add real-time monitoring.
- Develop advanced vehicle health analytics.

## 👩‍💻 Project Information

**Project Name:** DriveGuard AI

**Domain:** Artificial Intelligence and Machine Learning

**Category:** Vehicle Monitoring and Anomaly Detection

**Team Size:** 1

**Project Type:** Educational Prototype

---

*DriveGuard AI — Smarter Vehicle Monitoring Through AI.*
