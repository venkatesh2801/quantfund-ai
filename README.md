# QuantFund AI

<p align="center">
  <b>AI-powered Mutual Fund Risk Analysis & Recommendation Platform</b>
</p>

<p align="center">
  QuantFund AI combines financial analytics, machine learning, investor profiling, and interactive dashboards to help users analyze mutual funds and make data-driven investment decisions.
</p>

---

## Features

- Mutual fund risk analysis
- AI-powered risk classification
- CAGR, Volatility & Sharpe Ratio analysis
- Maximum Drawdown visualization
- Interactive financial dashboards
- Fund comparison system
- Investor risk profiling questionnaire
- Personalized fund recommendations
- SIP growth simulation
- Historical performance tracking

---

# Tech Stack

## Frontend
- React.js
- Vite
- HTML
- CSS
- JavaScript

## Backend
- FastAPI
- Python
- REST APIs

## Machine Learning
- Scikit-learn
- Random Forest Classifier

## Data Processing
- Pandas
- NumPy

## Visualization
- Recharts

---

# System Architecture

```text
User Interface (React.js)
        ↓
FastAPI REST APIs
        ↓
Business Logic Layer
        ↓
Analytics Engine + ML Model
        ↓
Financial Insights & Predictions
        ↓
Interactive Dashboard Output
```

---

# Core Modules

## Dashboard
Provides an overview of:
- Fund performance
- CAGR
- Volatility
- Risk-adjusted returns
- Interactive charts and statistics

---

## Fund Analysis
Performs detailed analysis for individual mutual funds:
- Historical NAV trends
- Risk classification
- Drawdown analysis
- Risk explanation
- Performance metrics

---

## Fund Comparison
Allows side-by-side comparison using:
- CAGR
- Volatility
- Sharpe Ratio
- Maximum Drawdown
- Risk Score

---

## Risk Profiling
Analyzes investor preferences including:
- Investment horizon
- Financial goals
- Risk appetite

Generates:
- Conservative
- Moderate
- Aggressive investor profiles

---

## Recommendation Engine
Provides personalized mutual fund recommendations based on:
- Investor profile
- Historical performance
- Risk metrics

---

## SIP Simulator
Projects future portfolio growth using:
- Monthly investment amount
- Investment duration
- Historical CAGR values

---

# Financial Metrics Used

| Metric | Description |
|--------|-------------|
| CAGR | Annualized investment growth rate |
| Volatility | Measures investment risk and fluctuation |
| Sharpe Ratio | Risk-adjusted return measurement |
| Maximum Drawdown | Largest decline from peak value |
| Risk Score | Composite risk evaluation score |

---

# Machine Learning Model

QuantFund AI uses a **Random Forest Classifier** to categorize mutual funds into:

- Low Risk
- Moderate Risk
- High Risk

### Input Features
- CAGR
- Volatility
- Sharpe Ratio
- Maximum Drawdown

The model helps simplify investment risk analysis for users.

---

# Project Workflow

```text
Historical NAV Data
        ↓
Financial Metric Calculation
        ↓
Machine Learning Risk Classification
        ↓
Investor Profiling
        ↓
Recommendation Engine
        ↓
Dashboard Visualization
```

---

# Installation

## Clone Repository

```bash
git clone https://github.com/your-username/quantfund-ai.git
cd quantfund-ai
```

---

# Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

Frontend runs on:
```text
http://localhost:5173
```

---

# Backend Setup

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

Backend runs on:
```text
http://127.0.0.1:8000
```

---

# Future Improvements

- Real-time mutual fund API integration
- Indian mutual fund dataset support
- Portfolio optimization engine
- AI-powered investment assistant
- User authentication system
- Cloud deployment
- Advanced market prediction models

---

# Learning Outcomes

This project helped in understanding:
- Full-stack application development
- Financial analytics
- REST API integration
- Machine learning workflows
- Data visualization
- Risk modeling
- Recommendation systems
- Investor profiling systems

---

# Author

### Venkatesh B

Computer Science Engineering (Artificial Intelligence)  
Sathyabama Institute of Science and Technology

GitHub:  
https://github.com/venkatesh2801
