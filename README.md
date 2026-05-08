# 🚦 Traffic Data Analyzer

A data analysis project that processes junction traffic data using **NumPy** to compute traffic statistics, identify peak hours, and detect congestion patterns.

---

## 📁 Project Structure

```
traffic_data_analyzer/
│
├── main.py          # Main analysis script
├── traffic.csv      # Dataset
└── README.md        # Project documentation
```

---

## 📊 Dataset

**File:** `traffic.csv`  
**Records:** 48,120 rows  
**Date Range:** November 2015 – June 2017  
**Junctions Covered:** 4 (Junction 1, 2, 3, 4)

| Column | Description |
|--------|-------------|
| `DateTime` | Hourly timestamp of the recording |
| `Junction` | Junction ID (1–4) |
| `Vehicles` | Number of vehicles recorded |
| `ID` | Unique record identifier |

---

## ⚙️ Requirements

- Python 3.x
- NumPy

Install dependencies:

```bash
pip install numpy
```

---

## 🚀 How to Run

```bash
python main.py
```

Make sure `traffic.csv` is in the **same directory** as `main.py`.

---

## 🔍 What the Script Does

The script performs the following analyses on the traffic dataset:

1. **Loads the dataset** using `numpy.genfromtxt`
2. **Average Traffic** — computes the mean vehicle count across all records
3. **Highest Traffic** — finds the maximum vehicle count recorded
4. **Lowest Traffic** — finds the minimum vehicle count recorded
5. **Peak Hour Detection** — identifies the hour of day with the highest traffic
6. **Congestion Analysis** — counts and lists all hours where traffic exceeded the average

---

## 📈 Sample Output

```
Data Loaded!!
Average Traffic: 22.79133416458853
Highest Traffic: 180
Lowest Traffic: 1
Peak Hour: 19
Peak Traffic: 180
Congested time points: 15997
Congested Hours:
[10 11 12 ... 12 20 20]
```

### Interpreting the Results

| Metric | Value | Meaning |
|--------|-------|---------|
| Average Traffic | ~22.79 vehicles/hour | Baseline traffic level |
| Highest Traffic | 180 vehicles | Busiest single hour recorded |
| Lowest Traffic | 1 vehicle | Quietest single hour recorded |
| Peak Hour | 19 (7 PM) | Evening rush hour is the busiest |
| Congested Time Points | 15,997 | Hours where vehicles exceeded the average |

---


## 🧠 Key Concepts Used

- `numpy.genfromtxt` — loading CSV data as string arrays
- `numpy.mean / max / min` — descriptive statistics
- `numpy.argmax` — finding index of maximum value
- Boolean masking — filtering congested time points
- String splitting — extracting hour from datetime strings

---

## 📌 Notes

- The script uses **only NumPy** (no pandas) for all data operations.
- Congestion is defined as any hour where vehicle count **exceeds the average**.
- The dataset covers **4 junctions** but the script currently analyses all junctions combined.

---

## 🔮 Possible Improvements

- Analyse traffic **per junction** separately
- Plot traffic trends using **Matplotlib**
- Detect congestion per **day of the week**
- Export results to a CSV or report

---


