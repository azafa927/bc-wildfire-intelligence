# 🔥 BC Wildfire Intelligence

### Historical Analytics, Climate Insights and Predictive Forecasting

## Project Overview

BC Wildfire Intelligence is an interactive analytics platform
developed as part of a Data Analytics Capstone project at SAIT.

The platform combines historical wildfire analysis, predictive
forecasting, machine learning and business intelligence to
explore wildfire activity across Canada, with a specific focus
on British Columbia.

## Key Features

- Interactive Streamlit web application
- Monthly and annual wildfire forecasts from 2021 to 2030
- Comparison of five forecasting models
- Historical wildfire analysis from 1950 to 2020
- Interactive Power BI dashboard integration
- Customizable forecasting filters
- Downloadable forecast results in CSV format

## Dataset Overview

| Metric | Value |
|---|---:|
| Canadian Wildfires | 413,334 |
| Canadian Area Burned | 127.20 million hectares |
| British Columbia Wildfires | 147,742 |
| Historical Period | 1950–2020 |
| Forecast Period | 2021–2030 |
| Forecasting Models | 5 |

## Forecasting Models

The project evaluates five predictive models:

1. Holt-Winters Exponential Smoothing
2. Seasonal ARIMA (SARIMA)
3. Linear Regression
4. Random Forest
5. XGBoost

## Model Evaluation

Models were evaluated using Mean Absolute Error (MAE),
Root Mean Squared Error (RMSE) and R².

| Model | MAE | RMSE | R² |
|---|---:|---:|---:|
| Holt-Winters | 68.76 | 127.42 | 0.41 |
| SARIMA | 69.61 | 128.31 | 0.40 |
| Random Forest | 79.44 | 159.36 | 0.08 |
| Linear Regression | 82.07 | 144.15 | 0.25 |
| XGBoost | 83.92 | 165.80 | 0.01 |

Holt-Winters achieved the lowest MAE and RMSE and the
highest R² among the five evaluated models.

## Technology Stack

- Python
- Streamlit
- Pandas
- NumPy
- Plotly
- Scikit-learn
- Statsmodels
- XGBoost
- Microsoft Power BI
- Jupyter Notebook

## Application Pages

### Home
Provides an overview of the project and navigation.

### Wildfire Forecasting
Allows users to compare monthly and annual predictions
and download selected forecast results.

### Model Comparison
Displays model performance using MAE, RMSE and R².

### Historical Analysis
Explores historical wildfire activity and seasonal patterns
across British Columbia.

### Power BI Dashboard
Provides interactive Canadian wildfire, climate and
geographical analysis.

## Project Structure

```text
wildfire-capstone/
├── .streamlit/
│   └── config.toml
├── app/
│   ├── home.py
│   └── pages/
├── data/
├── notebooks/
│   └── BC_Wildfire_Forecasting.ipynb
├── outputs/
│   ├── historical_wildfires.csv
│   ├── model_metrics.csv
│   └── wildfire_forecasts.csv
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Usage

Install the required Python libraries:

```bash
python -m pip install -r requirements.txt
```

Launch the Streamlit application from the project root:

```bash
python -m streamlit run app/home.py
```

## Limitations

- Forecasts are based on historical wildfire records
  through 2020.
- Forecasts do not directly incorporate climate variables.
- Predictions for 2021–2030 are model estimates, not
  observed wildfire counts.
- Long-term predictions may not capture extreme events
  or changing environmental conditions.
- The embedded Power BI report requires appropriate
  authentication and access permissions.
- This platform is intended for educational and analytical
  purposes, not operational emergency decision-making.

## Future Improvements

- Integrate updated wildfire records.
- Incorporate climate variables into forecasting models.
- Improve model accuracy and validation.
- Add prediction intervals.
- Automate data collection and model retraining.

## Acknowledgements

Developed as part of the Data Analytics Capstone project
at the Southern Alberta Institute of Technology (SAIT).
