
# RetailPulse AI
### E-Commerce Demand Forecasting & Decision Intelligence Platform

RetailPulse AI is a data science project focused on analyzing historical e-commerce sales data, forecasting product demand, and generating data-driven business insights.

The project uses the M5 Forecasting dataset to develop an end-to-end analytical pipeline covering data engineering, exploratory data analysis, statistical analysis, machine learning, and business decision intelligence.

## Project Objectives

- Analyze historical product-level sales data.
- Identify sales trends, seasonality, and demand patterns.
- Study the relationship between product prices and demand.
- Develop and evaluate demand forecasting models.
- Identify unusual demand patterns and potential sales risks.
- Simulate inventory and replenishment decisions using clearly defined assumptions.
- Present analytical findings through an interactive dashboard.

## Dataset

This project uses the M5 Forecasting dataset.

Dataset source:
https://www.kaggle.com/competitions/m5-forecasting-accuracy/data

The project uses three primary files:

| File | Description |
|---|---|
| sales_train_validation.csv | Historical daily product sales |
| calendar.csv | Dates, weekdays, events, and SNAP indicators |
| sell_prices.csv | Weekly product selling prices by store |

Note: Raw dataset files are not included in this repository.

## Technology Stack

**Programming:** Python

**Data Analysis:** Pandas, NumPy

**Data Storage:** PostgreSQL, Parquet

**Statistical Analysis:** SciPy, Statsmodels

**Machine Learning:** Scikit-learn, XGBoost

**Backend:** FastAPI

**Dashboard:** Streamlit, Plotly

**Development & Testing:** Git, GitHub, Pytest, Docker

Some technologies are planned and will be integrated as development progresses.

## Project Architecture

```text
RetailPulse-AI/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│
├── src/
│
├── scripts/
│
├── models/
│
├── reports/
│
├── README.md
└── .gitignore
```

## Development Roadmap

- [x] Project structure initialization
- [x] M5 dataset inspection
- [x] Dataset structure validation
- [x] Initial wide-to-long sales transformation
- [ ] Full dataset processing
- [ ] Calendar and price integration
- [ ] Data cleaning and validation
- [ ] Exploratory data analysis
- [ ] Statistical analysis and hypothesis testing
- [ ] Feature engineering
- [ ] Baseline forecasting model
- [ ] Machine learning forecasting models
- [ ] Model evaluation and cross-validation
- [ ] Demand risk and anomaly analysis
- [ ] Inventory decision simulation
- [ ] FastAPI backend
- [ ] Interactive Streamlit dashboard
- [ ] Testing, documentation, and deployment

## Current Progress

The initial data exploration phase is complete.

Work completed:
- Inspected the three M5 CSV files.
- Identified the dataset structure and key columns.
- Validated the relationship between sales days and calendar records.
- Converted a sample of sales data from wide format to long format.
- Integrated calendar dates with the transformed sales sample.

The full-scale data processing and modeling pipeline is still under development.

## Project Goals

The ultimate goal is to build a practical demand intelligence platform that connects historical sales analysis with forecasting and business decision-making.

This project is being developed incrementally, with emphasis on reproducibility, model evaluation, data quality, and explainable business insights.

## Author

Jatin Jhajharia

B.Tech – Computer Science and Engineering (AI Specialization)

GitHub: https://github.com/YOUR_USERNAME
