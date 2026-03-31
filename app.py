<<<<<<< HEAD
from flask import Flask, request, jsonify
import pickle
import os

app = Flask(__name__)

# Load model safely
model = pickle.load(open("model.pkl", "rb"))

# ✅ TEST ROUTE
@app.route('/')
def home():
    return "API Running 🚀"


# ✅ PREDICT ROUTE
@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()

        print("Received:", data)

        input_data = [[
            float(data['N']),
            float(data['P']),
            float(data['K']),
            float(data['temperature']),
            float(data['humidity']),
            float(data['ph']),
            float(data['rainfall'])
        ]]

        prediction = model.predict(input_data)

        print("Prediction:", prediction[0])

        return jsonify({
            "crop": prediction[0]
        })

    except Exception as e:
        return jsonify({
            "error": str(e)
        })


# ✅ IMPORTANT: Render entry point
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
=======
from flask import Flask, request, jsonify
import pickle
import os

app = Flask(__name__)

model = pickle.load(open("model.pkl", "rb"))

# TEST ROUTE
@app.route('/')
def home():
    return "API Running 🚀"

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json

    print("Received:", data)

    input_data = [[
        data['N'],
        data['P'],
        data['K'],
        data['temperature'],
        data['humidity'],
        data['ph'],
        data['rainfall']
    ]]

    prediction = model.predict(input_data)

    print("Prediction:", prediction[0])

    return jsonify({
        "crop": prediction[0]
    })

app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
>>>>>>> origin/main
