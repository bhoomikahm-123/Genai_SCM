# 🤖 AI-Based Supply Chain Management System (Generic)

## 📌 Overview
This project is a **Generative AI-powered Supply Chain Management (SCM) system** that can work with **any dataset**. It performs demand prediction, inventory analysis, and generates automated reports using AI-driven logic.

The system is designed to be **flexible, scalable, and dataset-independent**, making it suitable for real-world SCM scenarios.

---

## 🚀 Features

- 📊 Works with **any CSV dataset**
- 🔍 Automatically selects **numeric columns**
- 🤖 Uses **Machine Learning (Linear Regression)** for prediction
- 📦 Performs **inventory analysis**
- 🧾 Generates **AI-style automated reports**
- 📁 Allows **user to select dataset dynamically**
- ⚡ Simple and modular design

---

## 🛠️ Technologies Used

- Python
- Pandas
- Scikit-learn
- NumPy

---

## 📁 Project Structure
AI_SCM_Project/
│
├── data/
│   └── your_dataset.csv
│
├── src/
│   ├── preprocess.py
│   ├── model.py
│   ├── inventory.py
│   ├── report.py
│
├── main.py
└── README.md

## ▶️ How to Run

### 1. Install dependencies

```bash
pip install pandas scikit-learn numpy
```

### 2. Add dataset

Place any `.csv` file inside the `data/` folder

### 3. Run the project

```bash
python main.py
```

## 🧠 How It Works
User selects a dataset from the data/ folder
System extracts numeric columns automatically
Machine Learning model is trained on dataset
Future demand is predicted
Inventory status is analyzed
AI generates a report with insights and recommendations

## 📊 Example Output
```bash
Available Datasets:
1. sales_data.csv

Enter dataset number: 1

Predicted Value: 85.4

========= AI SCM REPORT =========

Predicted Demand : 85.4
Current Stock    : 60

Inventory Status : Restock Required

Action: Restock 25.4 units.

Insight: AI analyzed dataset patterns to optimize supply decisions.
```

This project demonstrates how Generative AI and Machine Learning can be integrated into Supply Chain Management to improve decision-making, optimize inventory, and automate reporting.

## 👩‍💻 Author
Bhoomika HM
