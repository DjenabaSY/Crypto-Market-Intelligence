# 🚀 Crypto Market Intelligence

## 📌 Project Overview

Crypto Market Intelligence is an end-to-end Data Analytics project designed to monitor cryptocurrency market trends using Python automation and Power BI visualization.

The solution automatically collects real-time cryptocurrency data from the CoinGecko API, stores historical records, generates trading signals, and updates a Power BI dashboard through an automated refresh pipeline.

This project demonstrates skills in Data Analytics, Business Intelligence, Data Automation, and Dashboard Development.

---

## 🎯 Business Objectives

* Monitor cryptocurrency market performance
* Track market capitalization and trading volume
* Identify top gainers and losers
* Generate Buy / Hold / Sell signals
* Build an automated reporting solution
* Create a reusable market intelligence pipeline

---

## 🛠 Tech Stack

### Data Collection

* Python
* Requests
* Pandas
* CoinGecko API

### Data Processing

* Pandas
* CSV Storage
* Data Cleaning

### Business Intelligence

* Power BI
* Power Query
* DAX

### Automation

* Windows Task Scheduler
* Power Automate

---

## ⚡ Key Capabilities

* Automated hourly data collection
* Historical market tracking
* Dynamic KPI generation
* Automated dashboard refresh
* Trading signal generation
* Near real-time market intelligence
* End-to-end analytics pipeline

---

## 🔄 Automation Workflow

This project runs automatically every hour.

### Data Collection

A Python script retrieves cryptocurrency market data from the CoinGecko API and appends new records to a historical dataset.

### Scheduled Execution

Windows Task Scheduler launches the script every hour, ensuring continuous market monitoring.

### Dashboard Refresh

Power Automate refreshes the Power BI dataset automatically, allowing the dashboard to display updated market information.

### End-to-End Pipeline

CoinGecko API
→ Python Script
→ Historical CSV Dataset
→ Windows Task Scheduler (Hourly)
→ Power BI Dataset Refresh
→ Updated Dashboard

---

## 📊 Dashboard Pages

### 1. Overview

Key indicators providing a high-level market view:

* Average Price
* Total Market Capitalization
* Total Trading Volume
* Market Share Distribution
* Dynamic Market Insights

---

### 2. Performance & Analysis

Performance monitoring and market comparison:

* Average 24h Change
* Market Trend Indicator
* Asset Performance Comparison
* Top Gainers
* Top Losers
* Advanced Market Analysis

---

### 3. Evolution

Historical market monitoring:

* Asset Evolution Over Time
* Market Trend Tracking
* Growth Analysis
* Historical Performance Monitoring

---

### 4. Signals

Trading decision support:

* Buy / Hold / Sell Signals
* Signal Distribution
* Trading Opportunities
* Automated Market Insights

---

## 📈 Data Pipeline

1. Extract cryptocurrency data from CoinGecko API
2. Clean and transform data using Pandas
3. Store historical records in CSV format
4. Generate trading signals
5. Load data into Power BI
6. Create KPIs and business insights
7. Refresh dashboard automatically every hour

---

## 📸 Dashboard Preview

### Overview

![Overview](screenshots/Overview.png)

### Performance & Analysis

![Performance & Analysis](screenshots/Performance & Analysis.png)

### Evolution

![Evolution](screenshots/Evolution.png)

### Signals

![Signals](screenshots/Signals.png)

---

## 📂 Repository Structure

```text
Crypto-Market-Intelligence/
│
├── data/
│   └── sample_crypto_data.csv
│
├── python/
│   └── crypto_collector.py
│
├── screenshots/
│   ├── overview.png
│   ├── performance_analysis.png
│   ├── evolution.png
│   └── signals.png
│
├── requirements.txt
├── .gitignore
└── README.md
```

## 🚀 Future Improvements

* Additional cryptocurrency indicators
* Multi-source data integration
* Predictive analytics
* AI-generated market insights
* Advanced portfolio monitoring

---

## 👤 Author

Djenaba SY

Data Analyst | Business Intelligence | Machine Learning

LinkedIn:
https://www.linkedin.com/in/djenaba-sy

GitHub:
https://github.com/DjenabaSY