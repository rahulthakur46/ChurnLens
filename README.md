# 💳 ChurnLens — Bank Customer Churn Predictor

<div align="center">

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Naive Bayes](https://img.shields.io/badge/Naive%20Bayes-Classifier-6366f1?style=for-the-badge)

**An AI-powered Streamlit web application that predicts bank customer churn using a Gaussian Naive Bayes classifier trained on 10,127 real customer records.**

*Created by **Rahul Thakur***

</div>

---

## 🚀 Live Demo

https://churnlens-eh5ltyjuxwsrurlzsppvkt.streamlit.app/

---

## 📸 Screenshots

> *(<img width="1920" height="1080" alt="Screenshot (60)" src="https://github.com/user-attachments/assets/493efbd2-6fd5-4d17-a48d-6c661f2fb12c" />
<img width="1920" height="1080" alt="Screenshot 2026-06-02 034127" src="https://github.com/user-attachments/assets/d6804eb3-88c0-4dee-8a01-e4eee8207ae9" />
<img width="1920" height="1080" alt="Screenshot 2026-06-02 034150" src="https://github.com/user-attachments/assets/9497e0f7-1fee-4162-a35d-c10f5c623ac4" />
<img width="1920" height="1080" alt="Screenshot 2026-06-02 034216" src="https://github.com/user-attachments/assets/c879ecf6-5a08-4454-a9c4-9e242f00e7f6" />
<img width="1920" height="1080" alt="Screenshot 2026-06-02 034235" src="https://github.com/user-attachments/assets/2d790c09-5544-4e71-bfaf-ddc6a4e1e8e2" />
<img width="1920" height="1080" alt="Screenshot 2026-06-02 034253" src="https://github.com/user-attachments/assets/40383db9-ccb7-4620-8b13-36c7e9ffd95b" />
)*

---

## 🎯 Features

| Feature | Description |
|---|---|
| 🔮 **Real-time Churn Prediction** | Predict churn instantly with 19 input features |
| 📊 **Confidence Scoring** | Dual probability bars for churn & retention |
| ⚡ **Risk Signal Detection** | Auto-detects High / Medium / Low risk flags |
| 💡 **Action Recommendations** | Business actions based on prediction result |
| 📈 **EDA Dashboard** | 10+ interactive charts across multiple segments |
| 📉 **Feature Analysis** | Active vs Churned comparison for all key metrics |
| 🔍 **Feature Correlation** | Correlation of every feature with churn target |
| 🗂️ **Dataset Explorer** | Filter, search, and explore all 10,127 records |
| 📐 **Statistical Summary** | Descriptive stats on filtered data |

---

## 🧠 Model Details

| Property | Value |
|---|---|
| Algorithm | Gaussian Naive Bayes |
| Dataset | BankChurners (Kaggle) |
| Total Records | 10,127 customers |
| Features Used | 19 |
| Target Variable | `Attrition_Flag` (Binary) |
| Train Accuracy | ~89.5% |
| Class Distribution | 84% Active · 16% Churned |

### 📌 Top Predictive Features
1. `Total_Trans_Ct` — Total transaction count
2. `Months_Inactive_12_mon` — Months of inactivity
3. `Total_Trans_Amt` — Total transaction amount
4. `Contacts_Count_12_mon` — Customer contact frequency
5. `Avg_Utilization_Ratio` — Credit utilization ratio
6. `Total_Relationship_Count` — Number of products held

---

## 🗂️ Project Structure

```
ChurnLens/
│
├── app.py                    # Main Streamlit application
├── naive_bayes_model.pkl     # Trained Naive Bayes model + encoders
├── features.pkl              # Feature list
├── BankChurners.csv          # Dataset (10,127 records)
└── README.md                 # Project documentation
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository
```bash
git clone https://github.com/<your-username>/ChurnLens.git
cd ChurnLens
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the app
```bash
streamlit run app.py
```

### 4. Open in browser
```
http://localhost:8501
```

---

## 📦 Requirements

```
streamlit
pandas
numpy
scikit-learn
pickle5
```

---

## 📊 Dataset

- **Source:** [Kaggle — Credit Card Customers](https://www.kaggle.com/datasets/sakshigoyal7/credit-card-customers)
- **Records:** 10,127 bank customers
- **Features:** 23 columns (19 used for prediction)
- **Target:** `Attrition_Flag` → Existing Customer / Attrited Customer

---

## 🖥️ App Tabs Overview

### 🔮 Predict Churn
Fill in all 19 customer features across 4 sections and get an instant prediction with confidence score, risk signals, and recommended actions.

### 📊 EDA Dashboard
Explore the dataset visually — attrition split, card category, income distribution, gender breakdown, churn rates by segment, and numerical distributions.

### 📈 Feature Analysis
Compare Active vs Churned customers on 6 key metrics, and view a full correlation table of every numeric feature with the churn target.

### 🗂️ Dataset Explorer
Filter the raw data by attrition status, card category, and gender. View color-coded records and statistical summaries.

### ℹ️ About
Project overview, tech stack, dataset info, and creator details.

---

## 👨‍💻 Author

**Rahul Thakur**
> Data Science · Machine Learning · Streamlit Apps

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
