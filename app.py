
from flask import Flask, render_template, request
import pickle
import pandas as pd

app = Flask(__name__)

# Load the trained machine learning model
with open("Model.pkl", "rb") as file:
    model = pickle.load(file)

# Features in the exact order expected by your model
features = [
    'bedrooms',
    'bathrooms',
    'sqft_living',
    'sqft_lot',
    'floors',
    'waterfront',
    'view',
    'condition',
    'sqft_above',
    'sqft_basement',
    'yr_built',
    'yr_renovated',
    'city',
    'country'
]


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():

    try:
        # Get input values from HTML form
        input_data = []

        for feature in features:
            value = float(request.form[feature])
            input_data.append(value)

        # Convert input into DataFrame
        input_df = pd.DataFrame(
            [input_data],
            columns=features
        )

        # Make prediction
        prediction = model.predict(input_df)

        predicted_price = round(float(prediction[0]), 2)

        return render_template(
            'index.html',
            prediction_text=f"Predicted House Price: {predicted_price:,.2f}"
        )

    except (ValueError, KeyError):
        return render_template(
            'index.html',
            error="Please enter valid numeric values in all fields."
        )

    except Exception:
        return render_template(
            'index.html',
            error="Prediction failed. Please check your inputs and model."
        )


if __name__ == '__main__':
    app.run(debug=True)
