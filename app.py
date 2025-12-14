from flask import Flask, render_template, request
from flask_cors import CORS, cross_origin
import pickle
import pandas as pd
import numpy as np
app = Flask(__name__)
CORS(app)
# load model
model = pickle.load(open("model/LinearRegressionModel.pkl", "rb"))
# load cleaned data
car = pd.read_csv("data/cleaned_car.csv")
@app.route("/", methods=["GET"])
def index():
    companies = sorted(car["company"].unique())
    car_models = sorted(car["name"].unique())
    years = sorted(car["year"].unique(), reverse=True)
    fuel_types = sorted(car["fuel_type"].unique())
    companies.insert(0, "Select Company")
    return render_template("index.html",companies=companies,car_models=car_models,years=years,fuel_types=fuel_types)
@app.route("/predict", methods=["POST"])
@cross_origin()
def predict():
    company = request.form.get("company")
    car_model = request.form.get("car_models")
    year = int(request.form.get("year"))
    driven = int(request.form.get("kilo_driven"))
    fuel_type = request.form.get("fuel_type")
    input_df = pd.DataFrame([[car_model, company, year, driven, fuel_type]],columns=["name", "company", "year", "kms_driven", "fuel_type"])
    # predict log price
    log_price = model.predict(input_df)[0]
    # convert back to actual price
    final_price = np.expm1(log_price)
    return str(int(final_price))

if __name__ == "__main__":
    app.run(debug=True)