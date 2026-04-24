
# 🩺 DiabetIQ – Diabetes Prediction Web App

DiabetIQ is a machine learning powered web application that predicts the likelihood of diabetes based on user health inputs.

The application is built using:

* Streamlit for the web interface
* Decision Tree Classifier for prediction
* Kaggle dataset for training

---

# 📌 Project Overview

This project uses health-related attributes such as glucose level, BMI, age, insulin, blood pressure, pregnancies, skin thickness, and family history to predict diabetes risk.

Users can enter their medical data through a modern interactive UI and instantly receive a prediction.

---

# 📂 Dataset Source

Dataset used for training:

Kaggle – PIMA Indians Diabetes Dataset

Typical Features:

* Pregnancies
* Glucose
* Blood Pressure
* Skin Thickness
* Insulin
* BMI
* Diabetes Pedigree Function
* Age
* Outcome (Target Variable)

---

# 🤖 Machine Learning Model

Model Used:

Decision Tree Classifier

Why Decision Tree?

* Easy to understand
* Good for classification problems
* Handles non-linear relationships
* Can be visualized easily

---

# 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Pickle
* Streamlit

---

# 🚀 How to Run the Project

## 1. Clone / Download Project

```bash
git clone <your-repo-link>
cd diabetiq
```

## 2. Install Requirements

```bash
pip install -r requirements.txt
```

## 3. Run Streamlit App

```bash
streamlit run app.py
```

---

# 📈 Model Workflow

1. Load Kaggle dataset
2. Data preprocessing
3. Train-test split
4. Train Decision Tree model
5. Save model using Pickle (`model.pkl`)
6. Integrate model into Streamlit UI
7. Predict based on user input

---

# 🎯 Input Parameters

The user enters:

* Age
* Pregnancies
* Glucose
* Insulin
* Blood Pressure
* Skin Thickness
* BMI
* Diabetes Pedigree Function

---

# 🧪 Prediction Output

The model returns:

* ✅ Low Risk
  or
* ⚠️ High Risk Detected

---

# ⚠️ Disclaimer

This application is for educational and informational purposes only.

It is **not** a substitute for professional medical diagnosis or treatment.

Please consult a qualified healthcare professional.

---

# 👨‍💻 Author

Developed by Aditya Nishad

---

# ⭐ Future Improvements

* Better model accuracy with Random Forest / XGBoost
* Probability score prediction
* Charts & analytics dashboard
* Cloud deployment
* Login system

---
