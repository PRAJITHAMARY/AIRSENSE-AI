
<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:15171C,40:222630,75:5C9C98,100:C9A96E&height=220&section=header&text=AIRSENSE-AI&fontSize=58&fontColor=E9E4DA&fontAlignY=38&animation=fadeIn&desc=ATMOSPHERIC%20INTELLIGENCE%20%7C%20PREDICTIVE%20ANALYTICS&descAlignY=60&descSize=15" width="100%"/>

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=19&duration=3000&pause=1000&color=C9A96E&center=true&vCenter=true&width=750&lines=Intelligent+Air+Quality+Prediction;Machine+Learning+%7C+Data+Science+%7C+Analytics;Predicting+AQI+Across+26+Indian+Cities;Turning+Pollution+Data+Into+Insights" />

<br/>

### AI-POWERED AIR QUALITY INDEX PREDICTION

**Transforming atmospheric data into intelligent environmental insights.**

<img src="https://img.shields.io/badge/PROJECT-AIRSENSE--AI-C9A96E?style=for-the-badge&labelColor=15171C"/>
<img src="https://img.shields.io/badge/DOMAIN-DATA%20SCIENCE-5C9C98?style=for-the-badge&labelColor=15171C"/>
<img src="https://img.shields.io/badge/ML-HIST%20GRADIENT%20BOOSTING-9B86BD?style=for-the-badge&labelColor=15171C"/>
<img src="https://img.shields.io/badge/INTERFACE-STREAMLIT-C78375?style=for-the-badge&labelColor=15171C"/>

<br/><br/>

[Overview](#-project-overview) •
[Features](#-key-features) •
[Performance](#-model-performance) •
[Workflow](#-technical-workflow) •
[Installation](#-installation)

</div>

---

## 🌍 PROJECT OVERVIEW

**AIRSENSE-AI** is an AI-powered Air Quality Index (AQI) prediction platform developed using Machine Learning and Streamlit.

The system estimates air quality using pollutant concentrations, geographical information and temporal features.

It uses an optimized **Hist Gradient Boosting Regressor** integrated with a complete preprocessing and prediction pipeline.

Users can select an Indian city, enter pollutant measurements and obtain an estimated AQI with its corresponding air quality category.

### Project Highlights

| Component | Details |
|---|---|
| Project Name | AIRSENSE-AI |
| Domain | Data Science & Machine Learning |
| Dataset | Indian City Day Air Quality Dataset |
| Cities Supported | 26 |
| Pollutant Inputs | 12 |
| Prediction Target | AQI |
| Selected Algorithm | Hist Gradient Boosting Regressor |
| Frontend | Streamlit |
| Model Persistence | Joblib |

---

## ✨ KEY FEATURES

<table>
<tr>
<td width="50%">

### 🧠 Machine Learning
- Optimized ML model
- Complete preprocessing pipeline
- Saved trained model
- Reproducible predictions

</td>
<td width="50%">

### 🌫️ AQI Prediction
- 26 Indian cities
- 12 pollutant parameters
- Date-based features
- Six AQI categories

</td>
</tr>
<tr>
<td width="50%">

### 📊 Model Analytics
- MAE, RMSE and R²
- Prediction error analysis
- City-wise evaluation
- AQI severity analysis

</td>
<td width="50%">

### 💻 Interactive Dashboard
- Streamlit interface
- City selection
- Date selection
- Pollutant input validation
- AQI prediction output

</td>
</tr>
</table>

---

## 🧪 POLLUTANT PARAMETERS

The prediction model uses 12 pollutant measurements.

| No. | Pollutant | Description |
|---:|---|---|
| 01 | PM2.5 | Fine particulate matter |
| 02 | PM10 | Coarse particulate matter |
| 03 | NO | Nitric oxide |
| 04 | NO2 | Nitrogen dioxide |
| 05 | NOx | Nitrogen oxides |
| 06 | NH3 | Ammonia |
| 07 | CO | Carbon monoxide |
| 08 | SO2 | Sulfur dioxide |
| 09 | O3 | Ozone |
| 10 | Benzene | Benzene concentration |
| 11 | Toluene | Toluene concentration |
| 12 | Xylene | Xylene concentration |

### Temporal Features

- Year
- Month
- Day
- Day of Week
- Season

---

## 🏆 MODEL PERFORMANCE

The optimized Hist Gradient Boosting Regressor achieved the following evaluation results.

<div align="center">

<img src="https://img.shields.io/badge/MAE-17.7407-C9A96E?style=for-the-badge&labelColor=15171C"/>
<img src="https://img.shields.io/badge/RMSE-30.2723-5C9C98?style=for-the-badge&labelColor=15171C"/>
<img src="https://img.shields.io/badge/R²-0.9152-9B86BD?style=for-the-badge&labelColor=15171C"/>

</div>

| Evaluation Metric | Result |
|---|---:|
| Mean Absolute Error (MAE) | **17.7407** |
| Root Mean Squared Error (RMSE) | **30.2723** |
| R² Score | **0.9152** |
| Prediction Correlation | **0.9573** |
| Median Absolute Error | **11.9103** |
| Within ±10 AQI | **43.17%** |
| Within ±20 AQI | **72.33%** |
| Within ±50 AQI | **94.74%** |
| Test Predictions | **8,832** |

### Optimized Model Configuration

| Hyperparameter | Value |
|---|---:|
| Algorithm | Hist Gradient Boosting |
| Configuration | HGB Conservative |
| Maximum Iterations | 250 |
| Learning Rate | 0.05 |
| Maximum Leaf Nodes | 15 |
| L2 Regularization | 1.0 |

> Evaluation note: The chronological test set was repeatedly used during model tuning and selection. These results are current test-set results, not an untouched independent final evaluation.

---

## ⚙️ TECHNICAL WORKFLOW

```text
                 AIRSENSE-AI
                      |
                      ▼
              DATA COLLECTION
                      |
                      ▼
               DATA EXPLORATION
                      |
                      ▼
              DATA PREPROCESSING
                      |
                      ▼
              FEATURE ENGINEERING
                      |
                      ▼
             CHRONOLOGICAL SPLIT
                      |
                      ▼
               MODEL TRAINING
                      |
                      ▼
            HYPERPARAMETER TUNING
                      |
                      ▼
              MODEL EVALUATION
                      |
                      ▼
             SAVED ML PIPELINE
                      |
                      ▼
              PREDICTION ENGINE
                      |
                      ▼
             STREAMLIT DASHBOARD
                      |
                      ▼
                  AQI OUTPUT
```

### Machine Learning Pipeline

1. Data ingestion
2. Exploratory data analysis
3. Missing value treatment
4. Feature engineering
5. Chronological train-test splitting
6. Regression model training
7. Hyperparameter optimization
8. Model evaluation
9. Model serialization
10. Streamlit application integration

---

## 🛠️ TECHNOLOGY STACK

<div align="center">

<img src="https://skillicons.dev/icons?i=python,git,github,vscode" />

<br/><br/>

<img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white"/>
<img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white"/>
<img src="https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white"/>
<img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white"/>
<img src="https://img.shields.io/badge/Joblib-222222?style=for-the-badge"/>

</div>

---

## 📂 PROJECT STRUCTURE

```text
AIRSENSE-AI/
│
├── app.py
│
├── prediction_engine.py
│
├── aqi_utils.py
│
├── requirements.txt
│
├── models/
│   ├── airsense_optimized_hgb_pipeline.joblib
│   └── model_metadata.json
│
└── README.md
```

### File Descriptions

| File | Description |
|---|---|
| app.py | Streamlit application |
| prediction_engine.py | Model loading and prediction |
| aqi_utils.py | AQI category utilities |
| requirements.txt | Project dependencies |
| `.joblib` | Trained ML pipeline |
| `model_metadata.json` | Model configuration and metrics |
| README.md | Project documentation |

---

## 🚀 INSTALLATION

### Step 1: Clone Repository

```bash
git clone https://github.com/PRAJITHAMARY/AIRSENSE-AI.git
```

### Step 2: Navigate to Project

```bash
cd AIRSENSE-AI
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run Streamlit Application

```bash
streamlit run app.py
```

### Step 5: Open Application

```text
http://localhost:8501
```

---

## 🌫️ AQI CATEGORIES

| AQI Range | Category |
|---|---|
| 0–50 | 🟢 Good |
| 51–100 | 🟢 Satisfactory |
| 101–200 | 🟡 Moderate |
| 201–300 | 🟠 Poor |
| 301–400 | 🔴 Very Poor |
| Above 400 | 🟣 Severe |

---

## 🔍 LIMITATIONS & FUTURE ENHANCEMENTS

### Current Limitations

- Prediction performance varies across cities.
- Extreme AQI observations are more challenging.
- Predictions depend on the quality of input pollutant measurements.
- Historical training data cannot represent every current atmospheric condition.
- Test-set reuse during tuning introduces selection bias.

### Future Enhancements

- Independent model validation
- Improved extreme AQI prediction
- City-specific model optimization
- Live air quality API integration
- Prediction history dashboard
- Periodic model retraining
- Advanced environmental analytics

---

## ⚠️ DISCLAIMER

AIRSENSE-AI generates machine learning-based AQI estimates using user-provided pollutant measurements and historical data.

The predictions are intended for educational, analytical and research purposes.

They are not official air quality measurements and should not replace government monitoring stations, certified environmental measurements or public health advisories.

---

## 👩‍💻 DEVELOPER

<div align="center">

### PRAJITHAMARY

**Data Science | Machine Learning | Predictive Analytics**

<a href="https://github.com/PRAJITHAMARY">
<img src="https://img.shields.io/badge/GitHub-PRAJITHAMARY-15171C?style=for-the-badge&logo=github&logoColor=C9A96E"/>
</a>

<br/><br/>

<a href="https://github.com/PRAJITHAMARY/AIRSENSE-AI">
<img src="https://img.shields.io/badge/EXPLORE-AIRSENSE--AI-5C9C98?style=for-the-badge&logo=github&logoColor=white"/>
</a>

<br/><br/>

**Turning Environmental Data Into Intelligent Predictions.**

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:15171C,40:222630,75:5C9C98,100:C9A96E&height=120&section=footer" width="100%"/>

</div>
