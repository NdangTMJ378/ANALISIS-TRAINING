# 🏠 House Price Prediction - Machine Learning Project

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Machine Learning](https://img.shields.io/badge/Machine-Learning-green)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-Regression-orange)
![Status](https://img.shields.io/badge/Project-Completed-brightgreen)

---

## 📌 Project Overview
This project implements a **Machine Learning regression model** to predict house prices based on several features such as:

- 📐 House area (m²)
- 🛏 Number of bedrooms
- 🛁 Number of bathrooms
- 📍 Distance to city center
- 🏗 House age

The trained model is deployed into a **local web application (Flask)**.

---

## 🎯 Objective
To build a regression model capable of predicting house prices accurately and deploy it as a simple web application.

---

## 🧠 Machine Learning Model

**Algorithm Used:**
- Linear Regression

**Evaluation Metrics:**
- R² Score
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)

📊 The model achieved strong performance with high R² score, indicating good predictive capability.

---

## 📈 Model Formula

The regression model follows the equation:

\[
Price = β₀ + β₁(Area) + β₂(Bedrooms)
\]

Where:
- β₁ represents the price increase per square meter
- β₂ represents the price increase per additional bedroom

---

## 🖥 Application Preview

(Add screenshot here later)

---

## 📂 Project Structure

```
ANALISIS-TRAINING/
│
├── model_harga_rumah.pkl
├── Prediksi_Harga_rumah_app.py
├── Prediksi Harga Rumah-1.ipynb
├── Prediksi Harga Rumah.csv
└── README.md
```

---

## ⚙️ Installation & Usage

### 1️⃣ Clone Repository
```bash
git clone https://github.com/NdangTMJ378/ANALISIS-TRAINING.git
```

### 2️⃣ Install Dependencies
```bash
pip install pandas numpy scikit-learn flask
```

### 3️⃣ Run Application
```bash
python Prediksi_Harga_rumah_app.py
```

Open browser:
```
http://127.0.0.1:5000
```

---

## 🛠 Tech Stack

- Python
- Pandas
- NumPy
- Scikit-learn
- Flask
- Git & GitHub

---

## 📚 Skills Demonstrated

- Data preprocessing
- Regression modeling
- Model evaluation
- Model serialization (.pkl)
- Web app deployment (Flask)
- Version control with Git
- GitHub project publishing

---

## 👨‍💻 Author

**Endang Tarmuji**  
Machine Learning & Data Science Enthusiast 🚀  
