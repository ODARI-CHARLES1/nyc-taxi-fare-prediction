import joblib 
import pandas as pd
from flask import Flask, request, render_template

app = Flask(__name__)



@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")

@app.route("/predict", methods=['POST'])
def predict():
    # Get input values from form
    p_longitude = float(request.form.get("p_longitude"))
    p_latitude = float(request.form.get("p_latitude"))
    d_longitude = float(request.form.get("d_longitude"))
    d_latitude = float(request.form.get("d_latitude"))
    passengerCount=float(request.form.get("passengerCount"))

    

    # Load model
    model = joblib.load('linear_model.joblib')

    # Create dataframe for prediction
    data = pd.DataFrame([[p_longitude, p_latitude, d_longitude, d_latitude,passengerCount]], 
                        columns=['pickup_longitude', 'pickup_latitude', 'dropoff_longitude', 'dropoff_latitude','passenger_count'])
    
    # Predict
    prediction = model.predict(data)[0]
    output = round(prediction, 2)

    return render_template('index.html', prediction_text=f"Predicted Price is $ {output}")

if __name__ == "__main__":
    app.run(debug=True)
