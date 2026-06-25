# 🩺 AI-Powered CKD Prediction & Medical Assistant

<div align="center">

<img src="https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge&logo=python" />
<img src="https://img.shields.io/badge/Machine%20Learning-Healthcare-success?style=for-the-badge" />
<img src="https://img.shields.io/badge/LangGraph-AI%20Workflow-purple?style=for-the-badge" />
<img src="https://img.shields.io/badge/Groq-LLM-orange?style=for-the-badge" />
<img src="https://img.shields.io/badge/Streamlit-Deployed-red?style=for-the-badge&logo=streamlit" />
<img src="https://img.shields.io/badge/SQLite-Database-blueviolet?style=for-the-badge&logo=sqlite" />

<br><br>

### 🚀 Chronic Kidney Disease Risk Prediction using Machine Learning + LangGraph + Groq LLM

🩺 Healthcare Analytics • 🤖 Generative AI • 🧠 LangGraph • 📊 Machine Learning • ☁️ Cloud Deployment

<br>

### 🌐 Live Demo

**https://ckd-ai-assistant-4aquh9tblctesifzng8ibd.streamlit.app**

<br>

<img src="https://img.shields.io/badge/Recall-Focused_Model-success?style=flat-square" />
<img src="https://img.shields.io/badge/Logistic_Regression-Final_Model-blue?style=flat-square" />
<img src="https://img.shields.io/badge/SMOTE-Class_Balancing-orange?style=flat-square" />
<img src="https://img.shields.io/badge/Medical_AI-Assistant-red?style=flat-square" />

</div>

---

# 🌟 Project Overview

This project is an AI-powered healthcare application designed to assess the potential risk of **Chronic Kidney Disease (CKD)** using Machine Learning and provide an intelligent medical assistant powered by **LangGraph + Groq LLM**.

The system combines:

* 🧠 Machine Learning based CKD Risk Prediction
* 🤖 AI Generated Medical Explanation
* 💬 Context-Aware Medical Chatbot
* 🔀 LangGraph Workflow Orchestration
* 🌐 Streamlit Web Application
* 🗄️ SQLite Data Storage

The goal is not to provide a medical diagnosis but to assist users with risk awareness and educational medical guidance.

---

# 🎯 Key Features

## 🔍 CKD Risk Prediction

Predicts potential CKD risk using:

* Age
* BMI
* Diabetes Status
* Hypertension
* Gender
* Smoking History
* Alcohol Consumption
* Physical Activity Level

---

## 🤖 AI Medical Assistant

After prediction:

✅ Personalized Medical Explanation

✅ Prevention Guidance

✅ Lifestyle Recommendations

✅ Specialist Recommendation

✅ Medical Safety Disclaimer

---

## 💬 Medical Chatbot

Built using LangGraph and Groq LLM.

Features:

* Context-Aware Conversation
* Chat History Support
* Hindi / English / Hinglish Responses
* Medical Question Answering
* Safety Restricted Responses

The chatbot remains focused on healthcare-related discussions.

---

# 🧠 Why Recall Was Chosen Instead of Accuracy

In healthcare applications, missing a high-risk patient can be more dangerous than generating additional false alarms.

### Primary Evaluation Metric

✅ Recall

instead of

❌ Accuracy

A model may achieve high accuracy while still missing actual disease-positive patients.

The final model was selected based on its ability to identify potentially high-risk CKD patients effectively.

---

# ⚙️ Machine Learning Pipeline

### Data Processing

* Data Cleaning
* Missing Value Handling
* Feature Engineering
* One-Hot Encoding
* Feature Selection
* Train-Test Split
* SMOTE Oversampling

---

## 🏆 Models Evaluated

| Model                       | Purpose                  |
| --------------------------- | ------------------------ |
| Logistic Regression         | Baseline Model           |
| Random Forest               | Ensemble Learning        |
| Logistic Regression + SMOTE | Class Imbalance Handling |
| Random Forest + SMOTE       | Balanced Ensemble        |
| XGBoost + SMOTE             | Boosting Approach        |
| Gradient Boosting + SMOTE   | Advanced Ensemble        |

---

# ✅ Final Model Selected

## Logistic Regression + SMOTE

### Why?

* Highest Recall Performance
* Better CKD Risk Detection
* Suitable for Healthcare Screening
* Stable Model Behavior
* Interpretable Predictions

---

# 🤖 LangGraph Workflow

```text
User Input
      │
      ▼
Machine Learning Prediction
      │
      ▼
LangGraph Router
      │
 ┌────┴────┐
 ▼         ▼

Initial    Medical
Explanation Chat

      │
      ▼

Groq LLM Response
```

---

# 🛠️ Technology Stack

## Machine Learning

* Python
* Pandas
* NumPy
* Scikit-Learn
* Imbalanced-Learn (SMOTE)

## Generative AI

* LangGraph
* LangChain
* Groq LLM
* Prompt Engineering

## Backend

* Python
* SQLite

## Frontend

* Streamlit

## Deployment

* GitHub
* Streamlit Community Cloud

---

# 📁 Project Structure

```text
CKD-AI-Assistant
│
├── app.py
├── backend.py
├── model.pkl
├── scaler.pkl
├── ckd.db
├── ckd.csv
├── train.ipynb
├── langgraph.ipynb
├── requirements.txt
└── README.md
```

---

# 🚀 Live Application

### Streamlit Deployment

https://ckd-ai-assistant-4aquh9tblctesifzng8ibd.streamlit.app

---

# 📊 Business Impact

This project demonstrates:

* Healthcare Risk Prediction
* Responsible AI Design
* LLM Integration with Traditional ML
* End-to-End Deployment
* Real-World AI Application Development

---

# ⚠️ Medical Disclaimer

This project is intended for educational and demonstration purposes only.

The Machine Learning model and AI assistant do not provide medical diagnoses, prescriptions, or treatment recommendations.

Users should consult qualified healthcare professionals for medical advice and diagnosis.

---

# 👨‍💻 Author

## Ashish Pal

### Data Analytics | Machine Learning | Generative AI

### Skills

* Python
* SQL
* Machine Learning
* LangChain
* LangGraph
* Streamlit
* Data Analytics

---

<div align="center">

⭐ If you found this project interesting, consider giving it a star.

Built with ❤️ by Ashish Pal

</div>
