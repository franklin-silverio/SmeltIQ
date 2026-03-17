# SmeltIQ — Alloy 6065 Quality Analysis

## 📌 Overview
Data analysis and quality prediction system for the aluminum alloy 6065 
casting process, based on spectrometry records from 50 production heats 
across 3 shifts and 2 furnaces.

## 🎯 Objectives
- Identify shifts and furnaces with highest norm compliance
- Predict whether a heat will meet quality parameters
- Detect anomalous heats before they fail
- Visualize findings in an interactive Power BI dashboard

## 🔍 Key Findings
- Only 10.7% of samples meet the official norm
- Shift C has the highest compliance rate (12.5%)
- Furnace 2 outperforms Furnace 1 in compliance (12% vs 9.3%)
- %Cu, %Si and %Cr account for 77% of rejections
- Final sampling stage doubles compliance vs Start and Middle stages
- 8 anomalous heats detected (5% of dataset)

## 🛠️ Tech Stack
- Python 3.10
- Pandas, NumPy
- Scikit-learn (Random Forest, Isolation Forest)
- Matplotlib, Seaborn
- Power BI
- Jupyter Notebook

## 📁 Project Structure
```
alloy6065_ds_portfolio/
├── data/
│   ├── raw/          # Original data
│   ├── processed/    # Transformed data
│   └── standards/    # Official 6065 norm
├── notebooks/
│   ├── 01_eda.ipynb
│   ├── 02_quality_analysis.ipynb
│   ├── 03_prediction.ipynb
│   └── 04_anomaly_detection.ipynb
├── src/
│   ├── standards_checker.py
│   └── data_loader.py
└── reports/          # Rankings, model and dashboard
```

## 📊 Model Results
- Algorithm: Random Forest Classifier
- Accuracy: 100% (150 record dataset)
- Most important feature: %Cu (35.2%)
- Note: Results should be validated with a larger dataset

## 💡 Business Recommendations
1. Train Shift B operators on %Cu, %Si and %Cr control
2. Leverage Furnace 1 quality potential with experienced operators
3. Strengthen process control during Middle sampling stage
4. Expand dataset to validate predictive model performance

## 📈 Dashboard
Interactive Power BI dashboard including:
- Overall compliance KPI
- Compliance by shift and furnace
- Quality score analysis
- Most failing elements
- Anomalous heats table