#  California House Price Predictor

An end-to-end Data Science project that predicts California median house values using machine learning.  
Includes full EDA, feature engineering, model comparison, and an interactive Streamlit web app.

![Python](https://img.shields.io/badge/Python-3.10-blue?logo=python)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-1.3-orange?logo=scikit-learn)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28-red?logo=streamlit)
![XGBoost](https://img.shields.io/badge/XGBoost-1.7-green)

---

##  Project Overview

| Item | Detail |
|---|---|
| **Dataset** | California Housing Dataset (Kaggle) |
| **Target** | `median_house_value` |
| **Task** | Regression |
| **Best Model** | XGBoost / Random Forest |

---

## 📁 Project Structure

```
california-house-price-predictor/
├── data/
│   └── housing.csv            ← Download from Kaggle (see below)
├── notebooks/
│   └── 01_eda_and_modeling.ipynb
├── models/
│   ├── best_model.pkl         ← Generated after running notebook
│   ├── scaler.pkl
│   ├── feature_columns.pkl
│   └── *.png                  ← EDA plots
├── app/
│   └── app.py                 ← Streamlit web app
├── requirements.txt
└── README.md
```

---

##  Features

- **Exploratory Data Analysis** — distributions, correlations, ocean proximity analysis
- **Geo Visualization** — interactive Plotly map of California housing prices
- **Feature Engineering** — rooms per household, bedrooms per room, population per household
- **Model Comparison** — Linear Regression vs Random Forest vs Gradient Boosting vs XGBoost
- **Streamlit App** — interactive UI to predict house price with live gauge chart and map

---

##  Model Results

| Model | MAE | RMSE | R² Score |
|---|---|---|---|
| Linear Regression | ~$55,000 | ~$74,000 | ~0.63 |
| Random Forest | ~$33,000 | ~$49,000 | ~0.81 |
| Gradient Boosting | ~$38,000 | ~$54,000 | ~0.77 |
| **XGBoost** | **~$31,000** | **~$47,000** | **~0.83** |

> Results may vary slightly depending on random seed and hyperparameters.

---

##  Setup & Run

### 1. Clone the repo
```bash
git clone https://github.com/AjayRJ07/california-house-price-predictor.git
cd california-house-price-predictor
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Download the dataset
- Go to [Kaggle — California Housing Prices](https://www.kaggle.com/datasets/camnugent/california-housing-prices)
- Download `housing.csv` and place it in the `data/` folder

### 4. Run the notebook
```bash
jupyter notebook notebooks/01_eda_and_modeling.ipynb
```
Run all cells — this trains and saves the model to `models/`.

### 5. Launch the Streamlit app
```bash
streamlit run app/app.py
```

---


##  Tech Stack

- **Python** — pandas, numpy, matplotlib, seaborn
- **ML** — scikit-learn, XGBoost
- **Visualization** — Plotly, Folium
- **Web App** — Streamlit
- **Serialization** — joblib

---

##  Author

**Ajay RJ**  
MS Computer Science  
[GitHub](https://github.com/AjayRJ07)
