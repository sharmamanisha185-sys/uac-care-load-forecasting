# Predictive Forecasting of Care Load & Placement Demand

## Project Overview
This project analyzes historical Unaccompanied Alien Children (UAC) program reporting data to understand care-load trends and explore forecasting approaches that may support preliminary placement and capacity planning.

The project combines data analysis, machine learning model comparison, and an interactive Streamlit dashboard.

## Business Problem
Organizations responsible for care and placement need to understand fluctuations in reported care load and movement into and out of care. Historical data can help explore trends and estimate near-term reported care-load values for preliminary planning.

## Objectives
- Analyze historical UAC care-load trends.
- Explore transfers and discharges.
- Perform exploratory data analysis.
- Develop and compare forecasting models.
- Evaluate model performance using MAE, RMSE, and WAPE.
- Present insights through an interactive dashboard.

## Dataset
The dataset contains 720 reported observations from January 12, 2023, to December 21, 2025.

### Variables
- Date
- CBP Apprehended and Placed
- Children in CBP Custody
- Transferred from CBP to HHS
- Children in HHS Care
- HHS Discharged

Reporting dates are irregular. Forecast steps therefore represent reported observations, not necessarily calendar days.

## Tools & Technologies
- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Google Colab
- Streamlit
- GitHub

## Forecasting Models
The following approaches were evaluated:
- Naive baseline forecast
- Random Forest
- Exponential Smoothing

## Model Evaluation

| Model | MAE | RMSE | WAPE |
|---|---:|---:|---:|
| Naive Forecast | 10.46 | 14.22 | 0.47% |
| Random Forest | 56.39 | 72.45 | 2.51% |
| Exponential Smoothing | 635.26 | 705.84 | 28.25% |

The Naive Forecast performed best on the chronological test dataset. It predicts each reported observation using the previous reported care-load value.

## Interactive Dashboard
The Streamlit dashboard includes:
- Care Load Overview
- Transfers & Discharges
- Forecasting
- Dataset Exploration
- Date filtering

## Project Files
- `Unified_Mentor_Predictive_Forecasting_of_Care_Load_&_Placement_Demand.ipynb` — analysis and forecasting notebook
- `app.py` — Streamlit dashboard application
- `uac_forecast_results (1).csv` — forecast results

## Limitations
- Reporting intervals are irregular.
- Forecasts are exploratory and should not be interpreted as validated operational capacity recommendations.
- The dataset does not include verified facility capacity thresholds.
- Model performance reflects the available chronological test period.

## Conclusion
This project demonstrates an end-to-end analytical workflow involving data preparation, exploratory analysis, forecasting model evaluation, and dashboard development.

## Author
Manisha
project: Unified Mentor Data Analytics
**Project:** Unified Mentor Data Analytics

## 6. Exploratory Data Analysis

Exploratory Data Analysis was conducted to understand historical care-load patterns and reported movement between CBP and HHS.

The analysis included:

- Visualizing reported HHS care-load trends over time.
- Examining transfers from CBP to HHS.
- Analyzing reported HHS discharges.
- Comparing transfers and discharges.
- Exploring changes in reported care-load levels.
- Reviewing reporting frequency.
- Identifying fluctuations and changes in reporting patterns.

### Key Observations

- Reported HHS care load varied considerably across the observation period.
- The dataset includes periods of decline and subsequent increases.
- Transfers and discharges provide useful context for understanding changes in reported care load.
- Reporting dates are irregular, which limits calendar-based trend interpretation.

  ## 7. Feature Engineering and Forecasting Models

### Feature Engineering

Historical features were created to help forecasting models learn from previously reported values.

The features included:

- Previous reported HHS care-load value.
- Seven previous reported observations lag.
- Previous reported transfers.
- Previous reported discharges.
- Rolling averages of care load, transfers, and discharges.

Because reporting dates are irregular, lag and rolling features represent reported observations rather than fixed calendar days.

### Forecasting Models

Three forecasting approaches were evaluated:

1. Naive Forecast
2. Exponential Smoothing
3. Random Forest Regression

The models were compared to understand whether more complex approaches improved forecasting accuracy over a simple historical baseline.

## 8. Model Evaluation and Results

The forecasting models were evaluated using a chronological 80% training and 20% testing split.

The following evaluation metrics were used:

- MAE (Mean Absolute Error)
- RMSE (Root Mean Squared Error)
- WAPE (Weighted Absolute Percentage Error)

### Model Performance Comparison

| Model | MAE | RMSE | WAPE |
|---|---:|---:|---:|
| Naive Forecast | 10.46 | 14.22 | 0.47% |
| Random Forest | 56.39 | 72.45 | 2.51% |
| Exponential Smoothing | 635.26 | 705.84 | 28.25% |

### Key Findings

- The Naive Forecast achieved the lowest error across the evaluated metrics.
- Random Forest performed better than Exponential Smoothing but did not outperform the Naive baseline.
- Exponential Smoothing showed substantially higher forecasting errors on the test dataset.
- The simple Naive Forecast was the best-performing model for this evaluation.

The results demonstrate that a more complex machine-learning model does not necessarily outperform a simple baseline.

The evaluation represents one-step-ahead forecasting on reported observations and should not be interpreted as validated long-term operational forecasting.

## 9. Interactive Dashboard

An interactive dashboard was developed using Streamlit to present the project's findings.

### Dashboard Features

- Care Load Overview
- Transfers and Discharges Analysis
- Forecasting Results
- Dataset Exploration
- Date-based filtering
- Interactive visualizations and data tables

The dashboard provides an accessible interface for exploring historical reported care-load patterns and forecast outputs.

## 10. Technology Stack

- Python
- Pandas
- NumPy
- Scikit-learn
- Statsmodels
- Matplotlib
- Streamlit
- Google Colab
- GitHub

## 11. Project Limitations

- Reporting dates are irregular and do not represent a complete daily series.
- Forecasts are based on historical reported observations.
- The evaluation uses a chronological test split and one-step-ahead forecasts.
- Forecasts should not be interpreted as validated long-term predictions.
- The dataset does not include facility capacity or placement availability, so actual capacity shortages cannot be determined.
- Further validation with additional operational data would be required before real-world planning use.

## 12. Conclusion

This project demonstrates an end-to-end data analytics and forecasting workflow using historical UAC program reporting data.

Exploratory analysis, feature engineering, model comparison, and an interactive dashboard were used to investigate reported care-load patterns.

The Naive Forecast performed best among the evaluated models, highlighting the importance of benchmarking machine-learning approaches against simple baselines.

The project provides a foundation for further forecasting research and data-driven planning.

## 13. Project Highlights

- End-to-end healthcare analytics project.
- Exploratory data analysis using Python.
- Forecasting model comparison and evaluation.
- Interactive Streamlit dashboard.
- Chronological model validation.
- Data-driven insights for preliminary care-load planning.

## 14. Author

**Manisha Sharma**

Healthcare Analytics | Data Analytics | Predictive Forecasting

GitHub: [sharmamanisha185-sys](https://github.com/sharmamanisha185-sys)


