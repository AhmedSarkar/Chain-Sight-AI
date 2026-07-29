# 📦 Chain Sight AI

An AI-powered Supply Chain Analytics Platform that combines FastAPI, PostgreSQL, Machine Learning, and Streamlit to forecast product demand, optimize inventory, and provide business insights.

---

## 🚀 Features

- Supplier Management
- Product Management
- Warehouse Management
- Inventory Tracking
- Order Management
- Shipment Tracking
- Demand Forecasting using Machine Learning
- Inventory Recommendation System
- Business Analytics Dashboard
- REST API with FastAPI

---

## 🛠 Tech Stack

### Backend
- FastAPI
- SQLAlchemy
- PostgreSQL

### Machine Learning
- Python
- Pandas
- NumPy
- Scikit-learn
- Random Forest Regressor

### Visualization
- Streamlit
- Matplotlib

### Database
- PostgreSQL

---

## 📂 Project Structure

```text
Chain Sight AI
│
├── app/
│   ├── config/
│   ├── database/
│   ├── ml/
│   ├── models/
│   ├── routers/
│   └── schemas/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── predictions/
│
├── ml/
│   ├── notebooks/
│   └── models/
│
├── streamlit_app/
│
├── requirements.txt
├── docker-compose.yml
└── README.md
```

---

## 🗄 Database Tables

- Suppliers
- Products
- Warehouses
- Inventory
- Orders
- Shipments

---

## 🤖 Machine Learning Pipeline

1. Data Extraction
2. Data Cleaning
3. Feature Engineering
4. Demand Forecasting
5. Inventory Recommendation
6. Model Evaluation
7. Business Insights

---

## 📊 Model Performance

| Model | MAE | RMSE | R² |
|------|------:|------:|------:|
| Linear Regression | 2.513 | 2.892 | -0.003 |
| Random Forest Regressor | 2.185 | 2.603 | 0.187 |

The Random Forest Regressor was selected as the final model because it achieved the best overall performance.

---

## 🌐 API Endpoints

### Suppliers

- GET /suppliers
- POST /suppliers

### Products

- GET /products
- POST /products

### Warehouses

- GET /warehouses
- POST /warehouses

### Inventory

- GET /inventory

### Orders

- GET /orders

### Shipments

- GET /shipments

### Machine Learning

- POST /prediction/predict-demand

---

## 📈 Dashboard

The Streamlit dashboard provides:

- Demand Forecasting
- Inventory Recommendations
- Warehouse Analytics
- Supplier Analytics
- Monthly Demand Trends

---

## ⚙ Installation

Clone the repository

```bash
git clone https://github.com/yourusername/Chain-Sight-AI.git
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run FastAPI

```bash
uvicorn app.main:app --reload
```

Run Streamlit

```bash
streamlit run streamlit_app/app.py
```

---

## 🎯 Future Improvements

- Deep Learning Demand Forecasting
- Real-time Inventory Monitoring
- Live Shipment Tracking
- Cloud Deployment
- Authentication & Role-Based Access

---

## 👨‍💻 Author

Ahmed Sarkar

Integrated MSc (IT) Student

Interested in Data Science, Machine Learning, Backend Development, and AI.