# 🏠 House Price Prediction Using Machine Learning

## 📌 Project Overview

The **House Price Prediction** project is a Machine Learning-based web application that predicts house prices based on various property features.

This project uses a **Multiple Linear Regression** model trained using Python and Scikit-learn. The trained model is integrated with Flask to create a web application where users can enter house details and get an estimated house price.

## 🚀 Technologies Used

- **Python** – Programming language
- **Machine Learning** – Multiple Linear Regression
- **Scikit-learn** – Model training and prediction
- **Pandas** – Data manipulation
- **NumPy** – Numerical computations
- **Flask** – Backend web framework
- **HTML** – Frontend structure
- **CSS** – Frontend styling
- **Pickle** – Saving and loading the trained model

## 📊 Features Used for Prediction

The model uses the following 14 input features:

1. Bedrooms
2. Bathrooms
3. Living Area (sqft)
4. Lot Area (sqft)
5. Floors
6. Waterfront
7. View
8. Condition
9. Square Feet Above
10. Square Feet Basement
11. Year Built
12. Year Renovated
13. City
14. Country

## ⚙️ Project Structure

```text
House-Price-Prediction/
│
├── app.py
├── House_Price_Prediction.pkl
├── requirements.txt
│
└── templates/
    └── index.html
```

## 💻 Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/your-username/House-Price-Prediction.git
```

### Step 2: Navigate to the Project Folder

```bash
cd House-Price-Prediction
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**

```bash
venv\Scripts\activate
```

### Step 4: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 5: Run the Flask Application

```bash
python app.py
```

### Step 6: Open in Browser

Visit the following URL:

```text
http://127.0.0.1:5000/
```

Enter the required house details and click the **Predict House Price** button to get the predicted result.

## 🧠 Machine Learning Algorithm

This project uses **Multiple Linear Regression**.

Multiple Linear Regression is a supervised Machine Learning algorithm that predicts a continuous numerical value using multiple independent variables.

The general equation is:

```text
Y = b0 + b1X1 + b2X2 + ... + bnXn
```

Where:

- Y = Predicted House Price
- b0 = Intercept
- b1, b2, ... bn = Model coefficients
- X1, X2, ... Xn = Input features

## 🌐 Web Application

The application provides a simple user interface where users can:

- Enter house-related information.
- Submit the details through a web form.
- Get house price predictions.
- View the predicted result instantly.

## 🎯 Project Objective

The main objective of this project is to understand how Machine Learning models can be integrated into real-world web applications using Flask.

It demonstrates the complete process of deploying a trained Machine Learning model through a user-friendly web interface.

## 🔮 Future Improvements

- Improve prediction accuracy.
- Add interactive data visualizations.
- Improve frontend design and user experience.
- Deploy the application on a cloud platform.
- Add more property-related features.

## 👨‍💻 Author

**Aravind Kumar**

B.Tech Computer Science Graduate | Aspiring Data Scientist

Interested in Python, Machine Learning, Data Science and Generative AI.

## ⭐ Support

If you find this project useful, please give this repository a star ⭐ on GitHub!