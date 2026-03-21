<<<<<<< HEAD
# 💳 Credit Card Fraud Detection using Deep Learning

This project detects fraudulent credit card transactions using Machine Learning and Deep Learning techniques.

Initially, a basic Artificial Neural Network (ANN) model was implemented. The project was later improved by adding SMOTE for handling imbalanced data and an LSTM model for better fraud detection performance.

---

## 🚀 Improvements

- Applied **SMOTE** to handle highly imbalanced dataset
- Implemented **LSTM model** for sequential pattern detection
- Improved fraud detection **recall and accuracy**
- Compared performance of **ANN vs LSTM**
- Enhanced overall model robustness

---

## ⚙️ Features

- Data preprocessing and feature scaling
- Train-test split (80-20)
- SMOTE for imbalance handling
- ANN model with Dropout layers
- LSTM model for sequence learning
- Model evaluation using classification metrics
- Flask web application for live predictions

---

## 🧠 Models Used

1. **Artificial Neural Network (ANN)**
2. **Long Short-Term Memory (LSTM)**

---

## 📊 Dataset

- Credit Card Fraud Detection Dataset (Kaggle)
- Transactions made by European cardholders in **2013**
- Contains **284,807 transactions**
- Highly imbalanced dataset (fraud cases < 1%)

Dataset link:  
https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud

---

## 📈 Results

- LSTM model performed better than ANN in detecting fraud cases
- Improved **recall** for fraudulent transactions
- Better handling of imbalanced data using SMOTE

---

## ⚙️ Tech Stack

- Python
- TensorFlow / Keras
- Scikit-learn
- Pandas, NumPy
- Flask
- HTML

## ▶️ How to Run

1. Install dependencies:
2. Run the application:
python app.py
3. Open in browser


---

## 📁 Project Structure
fake transaction detection/
│
├── app.py
├── fraud_detection.ipynb
├── fraud_model.h5
├── scaler.pkl
├── creditcard.csv
├── requirements.txt
├── templates/
│ └── index.html
└── README.md

---

## 🧠 Key Learnings

- Handling imbalanced datasets using SMOTE
- Applying deep learning models for classification
- Using LSTM for sequence-based pattern recognition
- Model evaluation using precision, recall, and F1-score

---

## 🚀 Future Improvements

- Add ensemble models (Random Forest + LSTM)
- Deploy model using cloud services
- Real-time fraud detection system

---

## 👨‍💻 Author

- Bommala Revanth Reddy 
(B.S.c AI&DS)

