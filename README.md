# Car Price Prediction Web App 
A machine learning–based web application that predicts the selling price of used cars based on key features such as company, model, year, fuel type, and kilometres driven.
This project focuses on **clean preprocessing, correct regression evaluation, and practical deployment** using Flask.
---
##  Tech Stack
- Python
- Pandas, NumPy
- Scikit-learn
- Flask
- HTML, CSS, Bootstrap
---
##  Machine Learning Approach
- Data cleaning and preprocessing
- Feature engineering (log transformation of price)
- One-Hot Encoding for categorical features
- Linear Regression model with a full preprocessing pipeline
- Evaluation using **MAE, RMSE, and R²**
---

##  Model Performance
- **R² Score:** ~0.74  
- **MAE (log scale):** ~0.30  
- **RMSE (log scale):** ~0.41  

The model performs well on mid-range vehicles, with higher variance for luxury and rare cars, which is expected for real-world marketplace data.
---

##  Web Application
- Flask backend loads the trained ML pipeline
- User inputs collected via a responsive HTML form
- Predictions handled asynchronously using AJAX
- Log-transformed predictions are converted back to actual prices before display

---

