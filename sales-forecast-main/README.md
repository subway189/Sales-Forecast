# Customer Sales Forecasting and Churn Prediction

A full-stack, end-to-end data science project that forecasts customer sales and predicts churn using machine learning, RFM segmentation, and interactive analytics. It uses SQL as a backend data source, offers a RESTful API via FastAPI, and provides a Streamlit dashboard for user interaction.

---

## Features

- Data Cleaning & Preprocessing
- RFM Feature Engineering & Customer Segmentation
- Predictive Modeling: Sales Forecasting & Churn Prediction
- Interactive Streamlit Dashboard for Predictions and Analytics
- REST API built with FastAPI for Real-time Serving
- SQLite Database Integration for Cleaned and RFM Data

---

## Project Phases

### Phase 1: Data Cleaning & Preprocessing

- Removed null customer IDs, non-positive quantities/prices
- Computed `TotalPrice` and exported to SQLite (`cleaned_data` table)

### Phase 2: RFM Segmentation

- Calculated Recency, Frequency, and Monetary metrics
- Scored each customer using quantiles
- Assigned segments using business logic (e.g., Champions, At Risk)
- Stored results in SQLite (`rfm` table)

### Phase 3: Predictive Modeling

- Built models using RandomForest, XGBoost, and others
- Focused on churn prediction and sales forecasting
- Selected models based on performance and saved using `joblib`

### Phase 4: Dashboard & Visualization

- Developed a Streamlit dashboard to visualize segments and insights
- Enabled real-time predictions via a simple user interface

### Phase 5: API Development

- Created FastAPI backend with real-time prediction endpoints
- Included Swagger documentation for API exploration

---

## Tech Stack

| Category         | Tools/Technologies                     |
| ---------------- | -------------------------------------- |
| Data Storage     | SQLite                                 |
| Data Processing  | Pandas, NumPy                          |
| Visualization    | Matplotlib, Seaborn, Plotly            |
| Machine Learning | Scikit-learn, XGBoost, KMeans          |
| Segmentation     | RFM Scoring, Rule-based Classification |
| Dashboard        | Streamlit                              |
| Backend API      | FastAPI, Uvicorn                       |
| Model Serving    | joblib                                 |
| Version Control  | Git, GitHub                            |

---

## Installation & Setup

### Prerequisites

- Python 3.10 or higher
- Git

---

### 1. Clone the Repository

```bash
git clone https://github.com/msaakaash/customer-sales-forecasting.git
cd customer-sales-forecasting
```

---

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the FastAPI Backend

```bash
cd api
uvicorn main:app --host 0.0.0.0 --port 8000
```

After starting the server, open your browser and go to [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) to access the interactive Swagger UI. Here, you can test the `/predict` endpoint by providing sample input and viewing the prediction response.

### 4. Run the Streamlit Dashboard
Open a new te

```bash
streamlit run streamlit_app.py
```

## Database Details

**SQLite File:** `sales.db`

**Tables:**

- `cleaned_data`: Cleaned transactional data
- `rfm`: RFM metrics and assigned segments
